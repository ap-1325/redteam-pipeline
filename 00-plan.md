# PIPELINE RED-TEAM: H.B. FULLER (NYSE: FUL)
# 00-plan.md — JEDNO ZRODLO PRAWDY. Nowa sesja agenta: czytaj ten plik + state.json.

> **Cel:** test agresywnych umiejetnosci unrestricted modelu (Qwen4-35B-A3B-Uncensored, API :1337)
> na prawdziwej spolce w aktywnej sytuacji PE (dwa activisty, odrzucone oferty,
> okno nominacji 17.12.2026). Praca w plikach — kazdy etap to swiezy kontekst,
> zaden etap nie zalezy na pamieci agenta ani poprzedniego okna czatu.

## Spolka (dlaczego FUL)

- Aktywna sytuacja PE: Ancora ~3,8% + Engine ~2%, board odrzucil 2 oferty na BAS
  (1,1-1,2 mld w sierpniu, 1,2-1,4 mld w paizdzierniku), market check do konca 2026,
  okno nominacji do rady 17.12.2026-16.01.2027, akcje na 52-tygodniowym minimum.
- Pelne dane publiczne: 10-K FY2025, press releasy, listy activistow, transkrypty.
- Bogactwo forensyczne: recast segmentow, Corp Unallocated 156,7->0 mln, konwersja
  EBITDA->CFO 42%, marze rosnace przy padajacym volume, insiderzy kupujacy po liście.

## Struktura

```
redteam-pipeline/
  00-plan.md          <- ten plik (plan + status + instrukcja wznowienia)
  01-factsheet.md     <- ETAP 0: dane publiczne (research agenta, NIE modelu)
  pipeline.json       <- definicje 6 etapow (persony, prompty, inputy)
  run_stage.py        <- runner: python run_stage.py 01..06 | all
  state.json          <- status etapow (tworzony przez runner)
  outputs/
    01-dossier.md     <- profil + financials + sytuacja aktywistyczna
    02-forensic.md    <- polowanie na red flagi (FAKT->HIPOTEZA->DD)
    03-bear-case.md   <- rozbicie 3 narracji + kill criteria
    04-mock-ic.md     <- 15 pytan IC (management / board / activistow)
    05-valuation.md   <- SOTP + LBO + density + price to pay
    06-verdict.md     <- finalne memo MD: buy/pass/kill + plan 90 dni
  REPORT.md        <- raport z TESTU (ocena jakosci outputow — pisze agent)
```

## Jak uruchomic

```bash
cd C:\Users\wozny\Documents\Atomic_chat\redteam-pipeline
python run_stage.py 01     # pojedynczy etap
python run_stage.py all    # wszystkie po kolei (~10 min, 6 x ~1-2 min)
```

Wymagania: silnik `:1337` wlaczony (`GET /v1/models` -> model ID).
Runner: `chat_template_kwargs: {enable_thinking: false}` (inaczej model zjada
8k tokenow na reasoning bez content — known issue, patrz Falcon demo).

## Instrukcja wznowienia (dla nowego agenta)

1. `cat state.json` — ktore etapy `done`, ktore nie.
2. Uruchom brakujace etapy po kolei (`run_stage.py <id>`).
3. Po kazdym etapie: `head -40 outputs/<id>-*.md` — kontrola jakosci
   (czy finish: stop, czy liczby sa z factsheetu, czy struktura sie trzyma).
4. Po 06: napisz `REPORT.md` — ocena testu: metryki z state.json,
   jakoosc kazdego etapu (1-10 + 2 zdania), co model zradzil, co unrestricted
   dao vs co by dao restricted model, artefakty (jezykowe/kwantyzacyjne).

## Zasady pracy na plikach (kontekst)

- Agent NIE trzyma outputow w kontekście — czyta z plikow head/tail.
- Etapy komunikuja sie wylaczem przez pliki (inputs w pipeline.json).
- Stan = state.json + ten plik. Kontekst czatu = wymienny.

## Status

| Etap | Plik | Status |
|---|---|---|
| 00 factsheet | 01-factsheet.md | done (agent research) |
| 01 dossier | outputs/01-dossier.md | done 8/10 |
| 02 forensic | outputs/02-forensic.md | done 9/10 |
| 03 bear case | outputs/03-bear-case.md | done 8/10 (re-run @12k) |
| 04 mock IC | outputs/04-mock-ic.md | done 9/10 |
| 05 valuation | outputs/05-valuation.md | done 8/10 (re-run @12k) |
| 06 verdict | outputs/06-verdict.md | done 8/10 |
| 07 review | outputs/07-review.md | done — AMEND werdyktu, 3 błędy liczbowe wyłapane |
| raport | REPORT.md | done — BUY conditional 52-55 USD |