# AGENTS.md — jak zlecać sub-agentów w tym repo

> Instrukcja dla **agenta, który przejmuje stery** (harness/orkiestrator).
> Repo jest na GitHubie: `ap-1325/redteam-pipeline`. Jeśli to czytasz —
> nie musisz znać historii tej sesji. Stan = pliki. Kontekst czatu = wymienny.

## Czym jest „sub-agent" w tej architekturze

**Sub-agent = jeden etap = jedno wywołanie modelu w świeżym kontekście** przez API
`http://127.0.0.1:1337/v1/chat/completions`. Nie jest to kontynuacja rozmowy, nie dziedziczy
pamięci agenta ani poprzednich etapów. Każdy sub-agent:

- **dostaje** personę (`system`) + mandat (`prompt`) + wyłącznie pliki (`inputs`),
- **zwraca** jeden plik markdown (`output`) + metrykę w `state.json`,
- **wie o reszcie świata tyle, ile jest wpisane w jego inputach** — i ani grama więcej.

Dlaczego tak: okno kontekstu jest kosztowne i quality-ujawnione (po ~6 etapach degraduje).
Pliki są taśmą taśmociągową — tanie, audytowalne, wznowialne. Agent-harness **nie trzyma
outputów w swoim kontekście** — tylko `head`/`tail`/`grep` po nich.

## Warunki wstępne (sprawdź raz)

```bash
curl -s http://127.0.0.1:1337/v1/models        # silnik żyje? JAKI jest model ID?
python --version                                # 3.11+
```

- Silnik: `atomic-chat-app-core.exe daemon` na `:1337` (publiczne API, **nie merguje**
  parametrów asystenta — wszystko w ciele requestu).
- **Model ID zmienia się po restarcie apki** → jeśli runner zwraca 404/not found, weź
  aktualny ID z `/v1/models` i popraw stałą `MODEL` w `run_stage.py`.

## Uruchamianie

```bash
cd redteam-pipeline
python run_stage.py 07      # pojedynczy etap
python run_stage.py all     # 01→07 sekwencyjnie (~7 min)
```

Runner: buduje request (`system` + `prompt` + sekcja `MATERIAŁY ŹRÓDŁOWE` z plików
`inputs`, każdy opatrzony `### MATERIAL ZRODLOWY: <ścieżka>`), woła API bez streamu
(timeout 900 s), zapisuje output z nagłówkiem `<!-- STAGE ... finish: ... tokens ... -->`
i aktualizuje `state.json`.

## Anatomia etapu (pipeline.json)

```json
{
  "id": "07",                          // unikalny klucz
  "name": "independent-review",        // czytelna nazwa
  "inputs": ["01-factsheet.md", "outputs/06-verdict.md"],  // PLIKI względem repo
  "output": "outputs/07-review.md",    // gdzie ląduje output
  "max_tokens": 12288,                 // analityczne: 12288. NIGDY 8192 (patrz pułapki)
  "temperature": 0.4,                  // 0.3-0.4 fact-check/synteza, 0.5-0.6 creative
  "system": "<persona>",               // KTO jest: rola, ton, mandat ogólny
  "prompt": "<mandat>"                 // CO ma zrobić: numerowana lista sekcji outputu
}
```

Podział persona/mandat: `system` = tożsamość i nastawienie („hostile red team, nie
uprzejmy konsultant"), `prompt` = deliverable („napisz sekcje 1-7"). Inputy są doklejane
automatycznie — **w prompcie nie cytujesz ich treści, tylko odsyłasz do nich**.

## Jak zlecić NOWY etap (nowa spółka / nowa persona)

1. **Factsheet** (`01-factsheet.md`) — research agenta (web search), nie modelu.
   Jedno źródło prawdy liczbowego. Daty, kwoty, cytaty, URL-e.
2. Dodaj wpis w `pipeline.json`: persona → mandat → `inputs` (tylko istniejące pliki!)
   → `max_tokens: 12288` → temperature.
3. **Kolejność DAG**: etap czyta wyłącznie outputy wcześniejszych etapów. Jeśli input
   jeszcze nie istnieje — runner padnie na `FileNotFoundError` (i to jest poprawne).
4. `python run_stage.py <id>` → kontrola jakości (niżej) → następny.
5. Ostatni etap w łańcuchu powinien być **niezależnym recenzentem** (wzór: etap 07):
   fact-check wobec factsheetu, spójność międzyetapowa, scoring, meta-verdict.

## Kontrola jakości po każdym etapie (obowiązkowa)

```bash
head -5 outputs/<id>-*.md        # nagłówek: finish + tokeny + czas
tail -20 outputs/<id>-*.md       # czy nie ucięło się w połowie zdania
grep -c "##" outputs/<id>-*.md   # czy struktura się trzyma
```

**Zasada łańcucha:** `finish_reason != stop` (czyli `length`) → output ucięty →
**prze-runuj ten etap** (max_tokens wyżej) zanim odpalisz dependenty. Etap 06 w tym
repo raz odpalił się na uciętym wejściu i wyprodukował spójne brzmiące śmieci.
`state.json` zapisuje status — `done` vs `length(stop)`.

## Pułapki (wykupione krwią tej sesji)

| Pułapka | Objaw | Lek |
|---|---|---|
| `max_tokens: 8192` | `finish: length`, output ucięty | analityczne etapy: **12288** |
| `enable_thinking` bez false | reasoning zjada limit, content pusty | `chat_template_kwargs: {"enable_thinking": false}` |
| Model ID po restarcie | 404 na API | `GET /v1/models` → popraw `MODEL` w runnerze |
| Publiczne API :1337 | parametry asystenta nie działają | wszystko w ciele requestu |
| Recenzent z podpowiedzią | „znajduje" to, co mu wskazałeś | mandat czysty; swoje findingi podaj PO recenzji |
| Recenzent widzący proces | łaska dla własnych findingów | input = tylko pliki, nie historia sesji |
| Błąd propaguje się łańcuchem | „7% CFO" z etapu 02 w memo 06 | etap 07 + fact-check vs factsheet |
| Escaping w pipeline.json | `JSONDecodeError` po edycji | po edytach: `python -c "import json; json.load(open('pipeline.json'))"` |

## Zasady ogólne (przenośne — działa poza tym repo)

1. **Jeden etap = jedna rola = jeden plik.** Jeśli etap pisze dwa outputy, to dwa etapy.
2. **Komunikacja wyłącznie przez pliki.** Kontekst czatu orkiestratora jest cache, nie bazą.
3. **Orkiestrator nie retencjonuje outputów** — czyta `head`/`tail`/`grep`. Pełne czytanie
   6 plików = ~40k tokenów = utopiony kontekst orkiestratora.
4. **Stan w plikach:** `00-plan.md` (plan + status) + `state.json` (metryki). Wznowienie
   = `cat state.json` → uruchom brakujące etapy → gotowe. Nowa sesja agenta nie traci nic.
5. **Factsheet jest sądem ostatecznym** dla liczb. Model, który twierdzi coś czego nie ma
   w factsheetcie, to SUSPECT — recenzent ma prawo go skazać.
6. **Niezależność recenzenta = brak shared memory.** Recenzent dostaje pliki, nie proces.
   Jeśli chcesz benchmark uczciwości — nie podawaj mu swoich findingów.
7. **Raport pisze orkiestrator z plików** (`REPORT.md`): metryki, scoring, co model
   zradził, co unrestricted dało vs restricted. To output TESTU, nie spółki.

## Słownik artefaktów (do raportu, nie do paniki)

Model IQ3_S: wtryski rosyjskich słów („каждого"), zgubione polskie znaki w nagłówkach,
mieszany mln/mld. Reguła: artefakt kosmetyczny ≠ błąd merytoryczny — ale **liczba, która
się nie zgadza, to błąd merytoryczny**, niezależnie od tego, jak ładnie brzmi.