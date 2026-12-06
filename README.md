# LLM Red-Team Pipeline — H.B. Fuller (NYSE: FUL)

Test **agresywnych umiejętności unrestricted modelu** na prawdziwej spółce w aktywnej
sytuacji private equity. Siedem etapów analitycznych, każdy w **świeżym kontekście**
modelu — komunikacja wyłącznie przez pliki. Zero dziedziczenia pamięci między etapami.

> **Stack:** Atomic Chat → `atomic-chat-app-core.exe` (router, API `127.0.0.1:1337`)
> → `strata-poly.exe` (backend) → **Qwen4-35B-A3B-Uncensored-AD-IQ3_S** (GGUF, CUDA,
> 131k kontekst). Agent-harness (pi) orkiestruje pipeline z powłoki.

## Cel

Grudzień 2026, H.B. Fuller: dwa fundusze aktywistyczne (Ancora ~3,8%, Engine ~2%),
board odrzucił dwie oferty na segment BAS (1,1 → 1,4 mld USD), market check do końca
roku, okno nominacji do rady 17.12–16.01, akcje na 52-tygodniowym minimum.
Pytanie badawcze: **czy lokalny model unrestricted napisze IC-grade deal file, stage po stage,
bez degradacji kontekstu — i czy wyłapie własne błędy?**

## Pipeline

```
00 factsheet.md    dane publiczne (research agenta, nie modelu)
01 dossier         senior PE associate      → profil, financials, oś czasu aktywistów
02 forensic        short-seller             → red flagi FAKT→HIPOTEZA→DD
03 bear case       hostile red team         → rozbicie 3 narracji + kill criteria
04 mock IC         sceptyczny członek IC    → 15 pytań (management/board/aktywiści)
05 valuation       PE valuation analyst     → SOTP, LBO, grid MOIC, price to pay
06 verdict         managing director        → memo: BUY/PASS/KILL + plan 90 dni
07 review          NIEZALEŻNY recenzent     → fact-check, spójność, amend werdyktu
```

Każdy etap czyta **wyłącznie pliki** (inputs w `pipeline.json`), pisze output do
`outputs/`, aktualizuje `state.json`. Pipeline jest wznowialny: nowa sesja agenta czyta
`00-plan.md` + `state.json` i kontynuuje od pierwszego nieukończonego etapu.

## Wyniki

| Etap | finish | completion tok | czas | ocena |
|---|---|---|---|---|
| 01 dossier | stop | 6 039 | 37 s | 8/10 |
| 02 forensic | stop | 8 129 | 50 s | 9/10 |
| 03 bear case | stop | 7 871 | 55 s | 8/10 |
| 04 mock IC | stop | 6 622 | 46 s | 9/10 |
| 05 valuation | stop | 8 100 | 53 s | 8/10 |
| 06 verdict | stop | 5 472 | 44 s | 8/10 |
| 07 review | stop | 9 120 | 69 s | — |

**42k + 9k tokenów outputu, ~6 minut generacji.** Etap 07 zmieścił cały deal file
(47k prompt) bez degradacji. Werdykt końcowy: **BUY conditional 52–55 USD** — amendowany
przez recenzenta: *„BAS sale jest necessary condition, nie nice-to-have"*.

**Co wyłapał niezależny recenzent (etap 07):**
- błąd arytmetyczny w forensyce („7% CFO" → 17,1%) propagowany 02 → 06,
- niespójność 700 vs 840 mln w bear case,
- dwie metryki akcji (55,3 vs 53,85 mln) nieskonfrontowane,
- „data centers" jako SUSPECT przełknięty przez 3 etapy bez źródła,
- **amend werdyktu**: przy 52–55 USD bez BAS sale IRR 13–16% (poniżej hurdle'a 20%),
  z BAS sale 23–25%. Próg graniczny ~47–48 USD.

Pełny raport: [`REPORT.md`](REPORT.md) · plan + wznowienie: [`00-plan.md`](00-plan.md) · **jak zlecać sub-agentów: [`AGENTS.md`](AGENTS.md)** · **Atomic Chat internals: [`NOTES-atomic-chat-internals.md`](NOTES-atomic-chat-internals.md)**

## Użycie

```bash
# wymagany silnik na :1337 (GET /v1/models)
python run_stage.py 01        # pojedynczy etap
python run_stage.py all       # cały pipeline sekwencyjnie
```

Kluczowe detale implementacyjne:
- `chat_template_kwargs: {enable_thinking: false}` — bez tego model zjada limit
  tokenów na reasoning bez contentu,
- etapy analityczne potrzebują `max_tokens: 12288` (przy 8192 dwa etapy ucięły się
  na `length`),
- runner zapisuje `finish_reason` — łańcuch należy przerywać gdy `!= stop`
  (etap 06 odpalił się raz na uciętym wejściu).

## Artefakty (uczciwie)

Kwantyzacja IQ3_S: wtryski rosyjskie („каждого"), zgubione polskie znaki w nagłówkach,
mln/mld w miejscach. Jednocześnie: model wykazał **popenowy bias deal-a** (cena wejścia
52–55 USD bez pokrycia w modelu LBO) — a następny etap go uwiarygodnił. Dopiero
niezależny recenzent to amendował. Architektura „każdy etap czyta tylko pliki" jest
jednocześnie siła (świeży kontekst) i słabość (błąd wędruje łańcuchem bez kontroli).

## Pliki

```
00-plan.md          plan, status, instrukcja wznowienia
01-factsheet.md     dane publiczne (etap 0)
pipeline.json       definicje 7 etapów (persony, prompty, inputy)
run_stage.py        runner
state.json          metryki per etap
outputs/01..07      pełne outputy (~148k znaków)
REPORT.md           raport z testu
```