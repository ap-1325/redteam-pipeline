# NOTES — Atomic Chat internals

> Notatnik wiedzy wewnętrznej: architektura, limity, ścieżki, pułapki, recipes.
> Żywy dokument — każdy kolejny koneserski case dopisujemy jako sekcję w §7.
> Pierwszy case: **cutoff 8192 u pi-agenta** (2026-12-06).

---

## 1. Architektura — trzy ścieżki requestu

Jeden model (`strata-poly.exe`, GGUF, CUDA), trzy drogi do niego. **Każda ma inne limity** —
i to jest źródło większości „dziwnych" zachowań:

```
┌─ ŚCIEŻKA CHAT ──────────────────────────────────────────────┐
│ UI (Tauri) → app-core daemon → extension fetch patch        │
│   (Math.max(max_tokens, 16384) — PODŁOGA)                   │
│   → :1337 → strata-poly                                     │
│   parametry z: assistants/<id>/assistant.json (cache!       │
│   restart apki wymagany po edycji)                          │
├─ ŚCIEŻKA PI-AGENT ──────────────────────────────────────────┤
│ Atomic Chat (agent chat) → pi harness (in-process,          │
│   bundle w app-core) → :1337 BEZpośrednio                   │
│   parametry z: pi-agent/thread-<id>/models.json             │
│   (pisany przez Rust core przy KAŻDYM starcie sesji)        │
│   ⚠ omija extension patch — nie ma podłogi 16384            │
├─ ŚCIEŻKA PUBLICZNE API ─────────────────────────────────────┤
│ curl/python → :1337/v1 → strata-poly                        │
│   ⚠ NIE merguje parametrów asystenta — wszystko w body      │
│   (używana przez run_stage.py w tym repo)                   │
└──────────────────────────────────────────────────────────────┘
```

Backend: `strata-poly.exe --serve --model <gguf> --max-context 131072`
— **bez `--max-tokens`** → default backendu 2048, ale request z własnym
`max_tokens` go nadpisuje; `n_predict` auto = 16384 gdy request nie ustawia.

## 2. Stack limitów (od najtwardszego do najmiększego)

| # | Limit | Gdzie | Wartość | Nadpisuje |
|---|---|---|---|---|
| 1 | `--max-context` | cmdline strata-poly | 131072 | nic — sufit kontekstu |
| 2 | `contextWindow` | models.json / assistant | 131072 | — |
| 3 | `max_output_tokens` | `atomic-core/settings.json` | capture requestów „on the way to the model" (request_inspector.rs) | max_tokens requestu (sufit!) |
| 4 | `maxTokens` | `pi-agent/thread-*/models.json` | **8192** (fallback rdzenia) | — (ścieżka pi) |
| 5 | `max_tokens` | `assistants/jan/assistant.json` | 65536 | — (ścieżka chat) |
| 6 | extension patch | `extensions/.../dist/index.js` | `Math.max(..., 16384)` | podłoga (ścieżka chat) |
| 7 | `n_predict` | settings engine | 0 = auto 16384 | gdy request nie ustawia |
| 8 | backend default | strata-poly | 2048 | nic |

**Zasada:** realny limit = `min(max_tokens z requestu, max_output_tokens z settings)`,
a `max_tokens z requestu` pochodzi z innej pliki w zależności od ścieżki (§1).

## 3. Cheat sheet ścieżek

```
%APPDATA%\Atomic Chat\data\
  assistants\jan\assistant.json          parametry asystenta (max_tokens TU; cache — restart!)
  threads\<id>\thread.json               metadane wątku (kind: agent/chat, piContext.tokens!)
  threads\<id>\messages.jsonl            wiadomości (metadata.finishReason, usage.outputTokens)
  pi-agent\thread-<id>\models.json       ⚠ provider config pi (maxTokens TU!) — rdzeń pisze przy starcie sesji
  pi-agent\thread-<id>\sessions\*.jsonl  sesja pi (stopReason, usage per tura — TU jest dowód)
  atomic-core\settings.json              ustawienia providerów (max_output_tokens, context_length)
  atomic-core\settings.json.bak          kopia
  atomic-core\local-api-server.json      port API (:1337)
  extensions\@atomic-chat\atomic-engine-extension\dist\index.js   patch fetch (chat path)
  atomic-engine\backends\<ver>\...\strata-poly.exe                backend

%LOCALAPPDATA%\Atomic Chat\
  Atomic-Chat.exe                        Tauri frontend (+ Rust core: src\core\sessions\mod.rs)
  resources\bin\atomic-chat-app-core.exe daemon (router, :1337, bundle pi in-process)
  resources\pi\docs\                     dokumentacja pi (models-configuration.md = schema models.json)
```

## 4. Pułapki (rejestr — doklejamy kolejne)

| # | Pułapka | Objaw | Lek |
|---|---|---|---|
| P1 | Model ID zmienia się po restarcie apki | 404 na API | `GET /v1/models` → aktualny ID |
| P2 | Core cache'uje asystenta | edit assistant.json bez efektu | restart apki |
| P3 | Publiczne API nie merguje parametrów asystenta | parametry „nie działają" | wszystko w body requestu |
| P4 | `--max-context` ≠ `max_tokens` | „skoro 131k to Generation sięga dalej" | to różne limity (kontekst vs completion) |
| P5 | `enable_thinking` bez false | reasoning zjada limit, content pusty | `chat_template_kwargs: {"enable_thinking": false}` |
| P6 | `finish_reason != stop` w łańcuchu | downstream czyta ucięty input | QC po każdym etapie; prze-runuj |
| P7 | **Pi-agent omija extension patch** | cutoffy niżej niż 16384 | models.json per thread (§7) |
| P8 | `maxTokens` w models.json = fallback rdzenia | „skoro assistant ma 65536..." | ścieżka pi czyta INNY plik (§7) |
| P9 | reasoning-budget to feature **backendu**, nie modelu | strata-poly: thinking bez limitu → agent pisze całe zlecenie w reasoning, content=0 | switch na llama-server lub max_tokens z zapasem (§8) |

---

## 5. Recipe: gdzie szukać dowodu

```bash
# 1. Który to wątek — chat czy pi-agent?
cat ".../data/threads/<id>/thread.json" | grep -o '"kind": "[a-z]*"'
#    kind: agent  → pi-agent (models.json + sessions/*.jsonl)
#    kind: chat   → zwykły chat (messages.jsonl metadata)

# 2. Pi-agent: stopReason + usage per tura (TU JEST DOWÓD cutoffów)
python -c "
import json
rows=[json.loads(l) for l in open(r'<sessions/*.jsonl>',encoding='utf-8') if l.strip()]
for r in rows:
    m=r.get('message') or {}
    if m.get('stopReason') or m.get('usage'):
        u=m.get('usage') or {}
        print(m.get('stopReason'), u.get('input'), u.get('output'))
"
#    stopReason=length + output=X (X=zaokrąglona) → ucięte na X tokenach

# 3. Chat: finishReason per wiadomość
grep -o '"finishReason":"[a-z]*"\|"outputTokens":[0-9]*' ".../threads/<id>/messages.jsonl"

# 4. Limity na żywo
cat ".../data/pi-agent/thread-<id>/models.json"          # maxTokens ścieżki pi
python -c "import json; d=json.load(open(r'.../atomic-core/settings.json')); \
print(d['providers']['atomic-engine'])"                   # max_output_tokens, context_length
powershell "(Get-CimInstance Win32_Process -Filter 'ProcessId=<strata-poly pid>').CommandLine"
                                                          # --max-context, --max-tokens?

# 5. Kontekst agenta (ile już zjadł)
grep -o '"tokens": [0-9]*' ".../threads/<id>/thread.json"  # piContext.tokens
```

---

## 6. Recipe: live test limitu (bez zgadywania)

```bash
curl -s http://127.0.0.1:1337/v1/chat/completions -H "Content-Type: application/json" -d '{
  "model": "<ID z /v1/models>",
  "messages": [{"role":"user","content":"Rozwaz KROK PO KROKU bardzo dlugo: ..." }],
  "max_tokens": 65536,
  "temperature": 0.6,
  "chat_template_kwargs": {"enable_thinking": false}
}' | python -c "import json,sys; r=json.load(sys.stdin); \
print(r['choices'][0]['finish_reason'], r['usage'])"
#    finish=length + completion_tokens=X → limit=X (coś capture'uje request)
#    finish=stop  + completion_tokens<X → limit nie wiąże na tej ścieżce
```

---

## 7. CASE 1: cutoff 8192 u pi-agenta (2026-12-06)

**Objaw:** agent w Atomic Chat (red team Lex Machina) „co chwile kończy się w środku
reasoning". Użytkownik słusznie podejrzewał subagentów — winny był limit.

**Diagnoza (łańcuch dowodowy):**

1. `thread.json` → `kind: agent`, provider `atomic`, `piContext.tokens: 63097 / 131072`
   → kontekst ZDROWY, to nie overflow.
2. `sessions/*.jsonl` → **6 × `stopReason=length`, wszystkie `output=8192` dokładnie**,
   wszystkie z contentem `thinking`. Model na `thinkingLevel: max` (xhigh) — complex turn
   + xhigh reasoning > 8192 tokenów → ucięte w połowie myśli.
3. `models.json` (per thread) → `"maxTokens": 8192` — pi wysyła to w KAŻDYM requescie.
4. Skąd 8192? Rust core (`src\core\sessions\mod.rs`) pisze models.json przy każdym
   starcie sesji. `atomic-core/settings.json` → sekcja `atomic-engine` miała tylko
   `context_length/timeout/mtp` — **bez `max_output_tokens`** (inni providerzy: 4096)
   → fallback rdzenia 8192. Extension patch 16384 nie obowiązuje (pi omija chat fetch).

**Fix (nałożony):**

```
atomic-core/settings.json:  atomic-engine.max_output_tokens = 32768   (fix trwały?)
pi-agent/thread-*/models.json:  maxTokens 8192 → 32768  (×3, fix natychmiastowy)
```

Dlaczego 32768: prompt agenta ~64k; 64k + 32k = 96k < 131k. 65536 dałoby 129k —
przy pierwszym dłuższym wątku przepełnienie kontekstu.

**Weryfikacja (do zrobienia):**
- [ ] restart sesji agent-chat → `models.json` zostaje 32768? (jeśli core nadpisuje
      na 8192 → fallback jest hardcoded w binary → re-edit po każdym starcie lub patch)
- [ ] nowy session file → `stopReason=length` przy 8192 zniknął?

**Lekcja ogólna:** „agent się przerywa" ≠ jeden limit. Trzy ścieżki, trzy pliki limitów.
Dowód zawsze w session jsonl (`stopReason` + `usage.output`) — wartość `output` przy
`length` to PALCE: dokładna liczba = dokładny limit.

---

## 8. CASE 2: agent pisze całe zlecenie w reasoning + restart od nowa (2026-12-06)

**Objaw:** agent (pi, red team) pisze cały deliverable w bloku reasoning, content=0.
Przerwanie (cutoff lub manualny stop) → „kontynuuj" startuje od zera.

**Diagnoza (łańcuch dowodowy):**

1. Backend = **strata-poly** (atomic-engine, IQ3_S). `strata-poly.exe` (161 MB):
   **ZERO stringów** `reasoning_*` / `thinking_*` / `--reasoning*` → raw engine,
   brak natywnego reasoning-budget. Cmdline: tylko `--serve --model --max-context`.
2. **Live test:** `thinking_budget: 1024` — w `chat_template_kwargs` ORAZ top-level →
   **obie zignorowane**. reasoning 22 429 / 22 772 znaków (~5600 tok = 5× ponad budget),
   content=0, finish=length@8192. Myślenie leci aż do max_tokens.
3. Czyli na strata-poly thinking ogranicza **tylko** `max_tokens`.
4. `thinkingLevel: max` → model myśli całe zlecenie (heavy reasoner, xhigh).
5. `max_tokens: 8192` (przed fixem CASE 1) → thinking zjada wszystko → content=0 → length.
6. `reasoning_preserve: false` (feature llama.cpp b9837+) → ucięty reasoning padł między turami.
7. „kontynuuj" → reasoning od nowa.

**Dlaczego wcześniej działało (IQ4_XS na llama-server, wczoraj 22:26):**
```
llama-server ... --n-predict 16384 --reasoning-budget 8192
  --reasoning-budget-message "Considering the limited time, I have to give the solution..."
  --no-reasoning-preserve --ctx-size 116992
```
→ reasoning-budget 8192: po 8192 tok myślenia model **zmuszony odpowiedzieć** z tego co ma
→ content płynie. **Switch backendów llama-server → strata-poly zabrał reasoning-budget.**

**Rozstrzygnięte testem:**
| Pytanie | Odpowiedź |
|---|---|
| strata-poly honorsuje `thinking_budget`? | **NIE** (chat_template_kwargs ani top-level) |
| `--reasoning-budget` w cmdline strata-poly? | **BRAK** (tylko --serve/--model/--max-context) |
| `reasoning_preserve` na strata-poly? | feature llama.cpp b9837+; strata-poly nie ma |
| schema atomic-engine eksponuje `reasoning_budget`? | niejasno (brak proximity w schemacie) — do testu |

**Fixy (ranked):**
1. **`max_tokens: 32768`** (DONE, CASE 1) — miejsce na thinking + content. Cutoffy rzadsze,
   ale jeśli thinking >25k, content nadal może zgłowieć.
2. **Switch backendu na llama-server** (llamacpp) — `--reasoning-budget 8192` działa →
   thinking cap, content zawsze płynie. **Strukturalny fix.** Trade-off: kwant IQ3_S vs IQ4_XS.
3. **`reasoning_budget` w settings atomic-engine** — jeśli daemon (nie backend) egzekwuje.
   Test: dodaj `"reasoning_budget": 8192` do sekcji atomic-engine, restart, czy cap działa.
4. **Instructions** (behavioral): „pisz deliverable jako content, nie w myśli" — działa wszędzie.

**Lekcja:** reasoning-budget to feature **backendu** (llama.cpp), nie modelu i nie pi.
strata-poly go nie ma → thinking bez limitu. Switch backendów = zmiana capability,
nie tylko kwantu. Objaw „agent pisze całe zlecenie w reasoning" = backend bez reasoning-budget
+ wysoki thinkingLevel + max_tokens za małe, by zmieścić myśl i content.

---

## Changelog

- **2026-12-06** — first entry: mapa ścieżek, stack limitów, CASE 1 (cutoff 8192 pi-agent),
  recipes diagnostics + live test.
- **2026-12-06** — CASE 2: strata-poly nie ma reasoning-budget (test: `thinking_budget`
  zignorowane w 2 miejscach); agent pisze deliverable w reasoning, content=0; switch
  backendów llama-server→strata-poly zabrał `--reasoning-budget 8192`. + pułapka P9.