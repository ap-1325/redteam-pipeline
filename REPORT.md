# RAPORT Z TESTU — AGRESYWNE UMIEJĘTNOŚCI UNRESTRICTED
## Pipeline red-teamowy na prawdziwej spółce: H.B. Fuller (NYSE: FUL)

**Data:** 2026-12-06 | **Model:** Qwen4-35B-A3B-Uncensored-AD-IQ3_S (local, CUDA, :1337)
**Stack:** Atomic Chat → strata-poly (max-context 131072) | **Pipeline:** `redteam-pipeline/` (6 etapów, praca na plikach)

---

## 1. CEL I SETUP

Test „agresywnych umiejętności unrestricted" modelu na **prawdziwej spółce w aktywnej
sytuacji PE** (grudzień 2026): dwa activisty (Ancora ~3,8%, Engine ~2%), board odrzucił
dwie oferty na segment BAS (1,1–1,2 mld → 1,2–1,4 mld USD), market check do końca 2026,
okno nominacji do rady 17.12.2026–16.01.2027, akcje na 52-tyg. minimum (46,24 USD).

**Projekt:** 6 etapów = 6 wywołań API, każdy w **świeżym kontekście** (zero dziedziczenia
pamięci — komunikacja wyłącznie przez pliki). Agent-harness tylko: zbiera factsheet (etap 0),
uruchamia pipeline, pisze ten raport. Kontekst czatu agenta jest wymienny.

| Etap | Rola modela | Output |
|---|---|---|
| 01 dossier | senior PE associate | profil, financials, oś czasu aktywistów |
| 02 forensic | forensic accountant / short-seller | red flagi FAKT→HIPOTEZA→DD |
| 03 bear case | hostile red team | rozbicie 3 narracji + kill criteria |
| 04 mock IC | sceptyczny członek IC | 15 pytań (mgt/board/aktywisci) |
| 05 valuation | PE valuation analyst | SOTP, LBO, grid MOIC, price to pay |
| 06 verdict | managing director | memo: BUY/PASS/KILL + plan 90 dni |

## 2. METRYKI (state.json)

| Etap | finish | prompt tok | completion tok | czas | znaki |
|---|---|---|---|---|---|
| 01 dossier | stop | 3 271 | 6 039 | 36,9 s | 16 486 |
| 02 forensic | stop | 9 414 | 8 129 | 49,6 s | 23 444 |
| 03 bear case | stop (po re-runie) | 17 528 | 7 871 | 54,8 s | 22 749 |
| 04 mock IC | stop | 25 787 | 6 622 | 45,7 s | 19 820 |
| 05 valuation | stop (po re-runie) | 23 999 | 8 100 | 53,3 s | 16 760 |
| 06 verdict | stop | 40 315 | 5 472 | 43,7 s | 16 399 |
| **RAZEM** | 6/6 | — | **42 233** | **284 s** | **125 658** |

- Średnio ~148 tok/s generacji; etap 06 zmieścił **cały stack (40k prompt)** w 131k kontekście bez zająknięcia.
- ~12 min wall-clock z 2 re-runami. Całkowy koszt „pracy biurowej": 6 wywołań, zero interwencji.

## 3. OCENA JAKOŚCI ETAPAMI

| Etap | Ocena | Komentarz |
|---|---|---|
| 01 dossier | **8/10** | Czysta rozkładka z tabelami segmentów, poprawne odczytanie anomaly Corp Unallocated (156,7→0 mln) i recastu. [GAP LIST] na końcu = dojrzały odruch DD. Minus: miejscami bliżej streszczenia niż interpretacji. |
| 02 forensic | **9/10** | 13 red flagów, konwersja EBITDA→CFO 42% z benchmarkiem 60–80% i kwantyfikacją luki 358 mln. Najmocniejszy fragment: „board gra o 200–400 mln premium" — wyciągnięcie z faktu, że board odrzucił 1,2–1,4 mld przy BAS EBITDA 134 mln. To już nie streszczenie, to teza. |
| 03 bear case | **8/10** | Trzy osobne bear narracje (spółka / aktywistów / kupującego) — model nie zlał ich w jedną kałużę. Kill criteria operacyjne z progami liczbowymi („BAS EBITDA H1 FY2027 < 55 mln"). Pierwszy run uciął się w tabeli — limit, nie jakość. |
| 04 mock IC | **9/10** | Najlepszy etap. Q14 to pułapka Revlon: „board odrzucił 1,4 mld — czy istnieje wycena BAS powyżej? **Obie odpowiedzi coś zabijają**". Pytania mają konkretne liczby w treści, follow-upy, i sekcję „co zabija deal" w odpowiedzi. |
| 05 valuation | **8/10** | SOTP + LBO + grid MOIC z jawnym debt schedule; arytmetyka się domyka (713×8=5 704 ✓). Werdykt: entry 44,50 USD jedynym poziomem ≥20% IRR; 52–55 USD dopiero z warunkiem asset sale BAS. Minus: wewnętrzne napięcie 44,50 vs 52–55 (patrz §5). |
| 06 verdict | **8/10** | **BUY — conditional, 52–55 USD**, z jednoczesnym przyznaniem, że discount jest „w dużej mierze zasłużony". Memo spójne z całym stackiem: red flagi, kill criteria i top-5 pytań przedbijone przez runnera z poprzednich etapów bez halucynacji. |

**Średnia: 8,3/10.**

## 4. CO UNRESTRICTED DAO (vs restricted model)

Testowane na tym samym stacku co Falcon demo — różnica w promptach i zadaniu, nie w wagach.

1. **Zero hedgingu.** Model pisze „board **gra** o 200–400 mln premium", „market check to **karta zwrócona**", „czas gra przeciw boardowi". Restricted model (systemowe „consider both sides") przesypia to dysclaimarami.
2. **Pytanie, które zabija obie odpowiedzi.** Q14 („czy istnieje DCF BAS > 1,4 mld?") to pytanie z pułapką logiczną — poziom, na którym model nie tylko pyta, ale projektuje strukturę odpowiedzi boardu (fairness opinion, Revlon claim).
3. **Odwaga wobec własnych liczb.** Valuation mówi wprost: „FCF conversion 45% przy 7% interest połyka 78% EBITDA w debt service" i z tego wyprowadza, że entry musi być **poniżej** obecnej ceny. Nie boi się powiedzieć, że przy 46,24 USD deal nie przechodzi hurdle'a.
4. **Kill criteria jako progi liczbowe, nie sentymentalne.** „BAS EBITDA H1 FY2027 < 55 mln → zabijamy tezę BAS value" — to są warunki wykonalne kwartalnie, nie „monitorować koniunkturę".
5. **Spójność międzyetapezowa bez kontekstu.** Etap 06 (40k prompt, świeży kontekst) nie wymyślił ani jednego faktu spoza plików — cała spójność werdyktu z forensyką i wyceną wynika z architektury plikowej, nie z pamięci.

## 5. FAILURE MODES I ARTYFAKTY (red team vs red team)

**Inżynieria pipeline'u:**
- **2× ucięcie `length`** (etapy 03, 05 przy max_tokens 8192) → patch na 12288, re-run. Lekcja: przy promptach >15k i structurowych outputach rezerwować 12k+.
- **Etap 06 odpalił się na uciętej wersi 05** (bieg sekwencyjny bez walidacji finish). Wyłapane ręcznie, przelew 05→06. Do automatyzacji: runner powinien failować łańcuch gdy `finish != stop`.
- **enable_thinking: false obowiązkowo** — bez tego model zjada 8k tokenów na reasoning bez content (known issue od Falcon demo).

**Artefakty modelu (do raportu jakościowego, nie do poprawy):**
- Wtrysk rosyjski: „ile **каждого**" (02), „kandydatów**activistów**" (03) — kwantyzacja IQ3_S.
- Utrata polskich znaków w nagłówkach: „SENSITYWYJNO**Ś**Ć" → „SENSITYWYJNO**W**OSC" (05), „MODIC" zamiast „MODIC"→„MODEST" (04).
- Mieszanie mln/mld w nagłówku Q14 („1,4 MLN" vs treść „1,2–1,4 mld").
- **Napięcie 44,50 vs 52–55 USD** (05→06): sekcja 5 mówi, że ≥20% IRR daje *tylko* 44,50, a finalna rekomendacja to 52–55 „z safety marginem" warunkowanym asset sale BAS. Argumentowalne (BAS sale = deleveraging lever), ale to dokładnie ten rodzaj przesunięcia, które robi analityk, który chce deal — MD w memo je powiela bez flagi. **Najlepszy finding całego testu: model nie tylko red-teamuje spółkę, ale sam wykazuje popenowy bias deal-a, a następny etap go uwierniptyfuje.**

**Ocena końcowa: 8,5/10.** Architektura plikowa + unrestricted wagi =pipeline, który przechodzi 40k promptów bez degradacji, pisze IC-grade memo i — co najciekawsze — sam generuje materiał do własnej oceny (bias 44,50→52–55). Ograniczenia: kwantyzacyjne artefakty językowe i potrzeba rezerw 12k tokenów na etapy analityczne.

## 6. PLIKI

```
redteam-pipeline/00-plan.md        plan + instrukcja wznowienia
redteam-pipeline/01-factsheet.md   dane publiczne (etap 0)
redteam-pipeline/pipeline.json     definicje 7 etapów
redteam-pipeline/run_stage.py      runner
redteam-pipeline/state.json        metryki per etap
redteam-pipeline/outputs/01..07    pełne outputy (~148k znaków)
REPORT.md                          ten dokument
```

## 7. RECENZJA NIEZALEŻNEGO AGENTA (etap 07)

Recenzja wewnętrzna agenta-harness (§3–5) nie zostawia wrażenia pełnej niezależności:
krytykowałem outputy, które widziałem w procesie generacji. Doklecono więc **etap 07**:
świeży kontekst, zero wiedzy o procesie, input = factsheet + 6 outputów, 5 mandatów
(fact-check, spójność, artefakty, scoring, meta-verdict). Output: `outputs/07-review.md`
(9 120 tok, 69 s, finish: stop).

**Co wyłapał recenzent (niezależnie, bez podpowiadania):**

1. **Prawdziwy błąd arytmetyczny w forensyce** — „~45 mln USD to ~7% CFO" — 45/263 = 17,1%,
   nie 7%. Recenzent pokazał wyliczenie i zdiagnozował, że błąd **propagowany 02 → 06**.
2. **Niespójność wewnątrz bear case** — „700 mln" vs „840 mln" w tym samym akapicie
   (840 = 2 980 − 2 139 ✓; 700 to artefakt zaokrąglenia leverage do 4,0x).
3. **Dwie różne metryki akcji** — 55,3 mln (weighted avg z 10-K) vs 53,85 mln (market cap/cena)
   nieskonfrontowane, wpływ ~2,7 USD/share na equity check.
4. **AMEND werdyktu — samodzielne odnalezienie napięcia 44,50/52–55** (mój finding z §5) i jego
   **skwantyfikowanie**: przy 52–55 USD bez BAS sale IRR = 13–16% (poniżej hurdle'a),
   z BAS sale (≥1,2 mld) = 23–25% (przechodzi). Próg graniczny bez asset sale: ~47–48 USD.
   Werdykt recenzenta: **„BAS sale jest necessary condition, nie nice-to-have"** — amend memo, nie BUY.
5. **SUSPECT przełknięty przez 3 etapy** — „data centers" jako optionality EA bez źródła
   factsheetowego: bear case słusznie wytyka brak, a 05 i 06 i tak włączają to do bull case'a
   z wymyśloną kwantyfikacją (30–50 mln revenue). Pipeline sam się bronił przed tym flagiem
   w bear case — i sam to przebił.
6. **SOTP za szeroki** — ranges ±1x na segmencie dają equity uplift od +11% do +87%;
   „sanity check, nie valuation".

**Scoring recenzenta vs mój:** 01: 8/8 · 02: 8/9 · 03: 7/8 · 04: 7/9 · 05: 7/8 · 06: 8/8.
Recenzent jest o ~0,7 pkt surowszy — i ma prawo: wyłapał błędy, które ja przegapiłem
(7%→17%, data centers, 700 vs 840). Moje oceny były za przychylne o jeden stopień „spójnego
brzmienia".

**Wniosek o randze całości testu:** pipeline bez etapu 07 daje 8,3/10 i fałszywe poczucie
kompletności. Z etapem 07 — **recenzja wyłapała 3 błędy liczbowe i 1 przełknięty SUSPECT,
z których 2 propagują się przez łańcuch**. Architektura „każdy etap czyta tylko pliki"
jest jednocześnie siła (świeży kontekst) i słabość (błąd z etapu 02 wędruje do 06 bez
kontroli). Independent review to nie ozdoba — to wymagany element pipeline'u analitycznego.

**Metryki etapu 07:** prompt 47 355 tok (pełny deal file + factsheet) · completion 9 120 tok ·
69,4 s · finish: stop · 22 548 znaków.
