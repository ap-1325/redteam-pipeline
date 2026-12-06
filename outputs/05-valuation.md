<!-- STAGE 05 (valuation) | finish: stop | completion_tokens: 8100 | prompt_tokens: 23999 | 53.3s | 2026-12-06 03:00 -->

# H.B. FULLER — PE VALUATION ANALYSIS

---

## 1. SUM-OF-THE-PARTS (SOTP)

### Założenia wyceny segmentów

| Parametr | Wartość | Źródło |
|---|---|---|
| HHC EBITDA FY25 | 244,4 mln | Factsheet, segment results |
| EA EBITDA FY25 | 236,0 mln | Factsheet, segment results |
| BAS EBITDA FY25 | 134,0 mln | Factsheet, segment results |
| Corp Unallocated EBITDA | −6,3 mln | Factsheet (drag kosztowy) |
| AMS + synergies (implied) | +92,0 mln | PF 713 − standalone 621 |
| PF EBITDA (z AMS) | 713,0 mln | Factsheet §3 |
| PF Net debt | 2 980 mln | Factsheet §3 (davemanuel.com) |
| Market cap | 2 490 mln | Factsheet §7 (cena 46,24 USD) |
| **Obecny EV** | **5 470 mln** | Market cap + net debt |
| **Obecny EV/EBITDA** | **7,7x** | 5 470 / 713 |

### Comps — multiple'y segmentowe

| Segment | Low multiple | Base multiple | High multiple | Uzasadnienie |
|---|---|---|---|---|
| **HHC** | 8,0x | 9,0x | 10,0x | Comps: hygiene/consumer adhesives (Henkel Adhesive Technologies ~9x, Sika ~11x z premium). HHC stagnujący (revenue +0,3%), ale Q4 marża +380 bps i defensive end-markets (higiena, health). Dyskonto za flat growth vs. 10–20 bps spread. |
| **EA** | 9,0x | 10,5x | 12,0x | Comps: engineering/specialty adhesives (Henkel ~10x, H.B. Fuller EA implikacja). EA rośnie +5,2% revenue, +17,7% EBITDA, marża 22,2% (+230 bps). Najwyższy multiple w portfelu — premium za growth + mix. Data centers = optionality. |
| **BAS** | 7,0x | 8,5x | 10,0x | Comps: construction/building adhesives (Sika construction ~8–9x, Bostik ~7–8x). BAS flat (revenue +0,4%, EBITDA +0,6%), Q4 organic −4,8%, EBITDA −7%. Najsłabszy cyklicznie. Oferta Ancory 2 = 9,0–10,4x — board mówi za mało. |
| **AMS** | 8,0x | 9,5x | 11,0x | Comps: medical adhesives (Smith+Nephew ~12x, Medtronic adjacencies ~10–14x, ale AMS standalone = mniejszy, więc discount). Cross-border integration risk. |
| **Corp** | — | — | — | Drag kosztowy, wyceniany jako ujemna wartość lub zero. |

### SOTP — trzy scenariusze

| Segment | EBITDA | Low (8–10x) | Base (8,5–10,5x) | High (10–12x) |
|---|---|---|---|---|
| **HHC** | 244,4 | 8,0x → 1 955 | 9,0x → 2 200 | 10,0x → 2 444 |
| **EA** | 236,0 | 9,0x → 2 124 | 10,5x → 2 478 | 12,0x → 2 832 |
| **BAS** | 134,0 | 7,0x → 938 | 8,5x → 1 139 | 10,0x → 1 340 |
| **AMS** | 92,0 | 8,0x → 736 | 9,5x → 874 | 11,0x → 1 012 |
| **Corp** | −6,3 | 0x → 0 | 0x → 0 | 0x → 0 |
| **SOTP EV** | **700,1** | **5 753** | **6 691** | **7 628** |
| **− Net debt** | | −2 980 | −2 980 | −2 980 |
| **SOTP Equity** | | **2 773** | **3 711** | **4 648** |
| **Market cap** | | 2 490 | 2 490 | 2 490 |
| **Uplift** | | **+11,4%** | **+49,0%** | **+86,7%** |
| **EV/SOTP** | | 5 753 | 6 691 | 7 628 |
| **Obecny EV** | | 5 470 | 5 470 | 5 470 |
| **Dyskonto EV** | | **−4,9%** | **−18,2%** | **−28,3%** |

### Gdzie jest dyskonto?

| Źródło dyskontu | Szacunek | Kwota |
|---|---|---|
| **Leverage 4,0x** — rynek zdyskontowuje EV/EBITDA o spread credit risk | ~0,5–1,0x turnu na każdym segmencie | ~350–700 mln |
| **Konwersja EBITDA→CFO 42%** — EBITDA nie zamienia się w cash, więc multiple na EBITDA jest mylący | ~0,5x group | ~350 mln |
| **Execution risk AMS** — cross-border integracja, synergies black box | ~0,5x na AMS + discount na group | ~200–400 mln |
| **Brak katalizatora** — board nie dał premium, market check bez konkretów | ~0,3–0,5x group | ~200–350 mln |
| **Łącznie dyskonto** | | **~1,1–1,8 mld** |

**Wniosek:** Dyskonto SOTP do obecnego EV wynosi **280 mln (low) do 2 160 mln (high)** — mediana ~1,2 mld. To spójne z tezą Engine (9–11x private market vs. 7,7x public) i z luką do deleveragingu (board potrzebuje asset sale, żeby domknąć math).

---

## 2. LBO ANALYSIS

### Krok 1: Entry — Equity Check

| Parametr | Wartość | Obliczenie |
|---|---|---|
| Cena rynkowa | 46,24 USD | Factsheet §7 |
| Premium | 30% | Standard premium 25–35% |
| **Cena offer** | **60,11 USD** | 46,24 × 1,30 |
| Shares outstanding | ~53,8 mln | Market cap 2 490 / 46,24 = 53,85 mln |
| **Offer market cap** | **3 237 mln** | 53,85 × 60,11 |
| + Net debt (PF) | 2 980 mln | Factsheet §3 |
| **Offer EV** | **6 217 mln** | 3 237 + 2 980 |
| **Entry EV/EBITDA** | **8,7x** | 6 217 / 713 |

### Krok 2: Struktura finansowania

| Tranzsa | Multiple | Kwota | Udział |
|---|---|---|---|
| **Senior secured term loan** | 3,5x EBITDA | 2 496 mln | 40,1% |
| **Senior secured notes** | 1,5x EBITDA | 1 070 mln | 17,2% |
| **Revolver (undrawn)** | — | 0 | 0% |
| **Łączny dług** | **5,0x EBITDA** | **3 566 mln** | **57,4%** |
| **Equity check** | | **2 651 mln** | **42,6%** |
| **Total uses** | | **6 217 mln** | **100%** |

**Źródło:** 5,0x EBITDA senior — typowy range 4,5–5,5x dla specialty chemicals z defensive revenue (HHC = 45% grupy). Revolver jako liquidity buffer, nie funding source.

### Krok 3: Debt schedule i deleveraging (3 lata)

**Założenia operacyjne:**

| Parametr | Wartość | Uzasadnienie |
|---|---|---|
| PF EBITDA (Year 0) | 713 mln | Factsheet §3 |
| EBITDA CAGR | 3% (base) | Organic ~1% + synergies AMS + QL |
| Interest rate — senior TL | SOFR + 275 bps ≈ 7,0% | Typowy LBO pricing 2026 |
| Interest rate — senior notes | 6,5% | Stały kupon |
| **Łączny interest expense** | ~6,85% blended | 2 496×7,0% + 1 070×6,5% |
| Capex | 3,5% revenue ≈ 122 mln | Chemia specjalistyczna benchmark |
| ΔNWC | 0 (neutral) | Normalizacja po jednorazowym drag-u |
| **Cash conversion EBITDA→FCF** | ~55% | Poprawa z 42% po NWC normalization + QL |
| Cash sweep | 100% FCF na spłatę długu | Standard LBO covenant |

**Roczny FCF do spłaty:**

| Rok | EBITDA | − Interest | − Capex | − Tax (25%) | = FCF | Debt spłacony |
|---|---|---|---|---|---|---|
| | | | | | | |
| **Y1** | 734 | 244 | 126 | 91 | 273 | 273 |
| **Y2** | 756 | 225 | 129 | 100 | 302 | 302 |
| **Y3** | 779 | 204 | 133 | 110 | 332 | 332 |

*Interest Y1: 3 566 × 6,85% = 244 mln. Po spłacie 273 mln, debt = 3 293 mln → interest Y2 = 3 293 × 6,85% = 226 mln.*
*Tax: 25% × (EBITDA − D&A − interest). Uproszczoncie: 25% × (EBITDA − 150 D&A − interest).*

**Deleveraging schedule:**

| | Y0 (Entry) | Y1 | Y2 | Y3 |
|---|---|---|---|---|
| EBITDA | 713 | 734 | 756 | 779 |
| Dług (początek) | 3 566 | 3 293 | 2 991 | 2 689 |
| FCF sweep | — | 273 | 302 | 332 |
| **Dług (koniec)** | **3 566** | **3 293** | **2 991** | **2 689** |
| **Net debt / EBITDA** | **5,0x** | **4,5x** | **4,0x** | **3,5x** |

### Krok 4: Exit — IRR i MOIC

**Exit EV = Exit multiple × Y3 EBITDA (779 mln)**

| Exit multiple | Exit EV | − Net debt Y3 | Exit equity | MOIC | IRR (3 lata) |
|---|---|---|---|---|---|
| **8,0x** | 6 232 | 2 689 | 3 543 | **1,34x** | **10,1%** |
| **9,0x** | 7 011 | 2 689 | 4 322 | **1,63x** | **17,7%** |
| **10,0x** | 7 790 | 2 689 | 5 101 | **1,92x** | **24,3%** |

*IRR = (MOIC)^(1/3) − 1*

**Kontrolne:**
- 8,0x exit: (3 543/2 651)^(1/3) − 1 = (1,336)^0,333 − 1 = 10,1% ✓
- 9,0x exit: (4 322/2 651)^(1/3) − 1 = (1,630)^0,333 − 1 = 17,7% ✓
- 10,0x exit: (5 101/2 651)^(1/3) − 1 = (1,924)^0,333 − 1 = 24,3% ✓

### Wniosek LBO

Przy entry 8,7x i exit 9,0x (flat do lekko w górę), MOIC = 1,63x, IRR = 17,7% — **poniżej hurdle 20%**. Deal działa przy exit ≥ 9,5x lub przy wyższym EBITDA CAGR. Kluczowe: deleveraging z 5,0x do 3,5x jest realny (FCF sweep), ale **equity value creation zależy od multiple expansion, nie od deleveragingu** — bo deleveraging oddaje 877 mln długu, ale equity rośnie tylko o 1 550–2 450 mln w zależności od exit multiple.

---

## 3. SENSITYWYWNOSC — GRID MOIC

### Grid: Exit multiple × EBITDA CAGR → MOIC (3 lata)

**EBITDA Y3 przy różnych CAGR:**

| CAGR | Y1 | Y2 | Y3 |
|---|---|---|---|
| 0% | 713 | 713 | 713 |
| 3% | 734 | 756 | 779 |
| 6% | 756 | 801 | 849 |

**FCF sweep i debt schedule przy różnych CAGR:**

*Interest blended 6,85%. Capex 3,5% revenue. Tax 25% na (EBITDA − 150 D&A − interest).*

**CAGR 0%:**

| | Y1 | Y2 | Y3 |
|---|---|---|---|
| EBITDA | 713 | 713 | 713 |
| Interest | 244 | 226 | 207 |
| Capex | 122 | 122 | 122 |
| Tax | 87 | 88 | 89 |
| FCF | 260 | 277 | 295 |
| Debt end | 3 306 | 3 029 | 2 734 |

**CAGR 3%:** (jak wyżej)

| | Y1 | Y2 | Y3 |
|---|---|---|---|
| Debt end | 3 293 | 2 991 | 2 689 |

**CAGR 6%:**

| | Y1 | Y2 | Y3 |
|---|---|---|---|
| EBITDA | 756 | 801 | 849 |
| Interest | 244 | 223 | 200 |
| Capex | 129 | 137 | 145 |
| Tax | 97 | 111 | 126 |
| FCF | 286 | 330 | 378 |
| Debt end | 3 280 | 2 950 | 2 572 |

### GRID MOIC (equity check 2 651 mln)

| | **Exit 8,0x** | **Exit 9,0x** | **Exit 10,0x** |
|---|---|---|---|
| **CAGR 0%** | | | |
| Exit EV | 5 704 | 6 417 | 7 130 |
| − Debt Y3 | 2 734 | 2 734 | 2 734 |
| Exit equity | 2 970 | 3 683 | 4 396 |
| **MOIC** | **1,12x** | **1,39x** | **1,66x** |
| **IRR** | **3,8%** | **11,6%** | **18,4%** |
| | | | |
| **CAGR 3%** | | | |
| Exit EV | 6 232 | 7 011 | 7 790 |
| − Debt Y3 | 2 689 | 2 689 | 2 689 |
| Exit equity | 3 543 | 4 322 | 5 101 |
| **MOIC** | **1,34x** | **1,63x** | **1,92x** |
| **IRR** | **10,1%** | **17,7%** | **24,3%** |
| | | | |
| **CAGR 6%** | | | |
| Exit EV | 6 792 | 7 641 | 8 490 |
| − Debt Y3 | 2 572 | 2 572 | 2 572 |
| Exit equity | 4 220 | 5 069 | 5 918 |
| **MOIC** | **1,59x** | **1,91x** | **2,23x** |
| **IRR** | **16,7%** | **24,1%** | **30,5%** |

### Gdzie deal umiera?

| Komórka | MOIC | IRR | Werdykt |
|---|---|---|---|
| **8x / 0%** | **1,12x** | **3,8%** | **Deal martwy.** Flat EBITDA + de-rating = equity zyskuje 12% przez 3 lata. To nie jest LBO, to obligacje z equity kicker-em. |
| **8x / 3%** | 1,34x | 10,1% | **Deal nie działa.** Poniżej hurdle 15%, a ryzyko jest na poziomie buyout. |
| **9x / 0%** | 1,39x | 11,6% | **Deal nie działa.** Nawet przy flat EBITDA, 9x exit nie wystarcza. |
| **8x / 6%** | 1,59x | 16,7% | **Na granicy.** High growth ratuje niski exit, ale IRR < 20%. |
| **9x / 3%** | 1,63x | 17,7% | **Bazowy case — tuż pod hurdle.** |
| **10x / 3%** | 1,92x | 24,3% | **Deal działa.** Multiple expansion + moderate growth. |
| **10x / 6%** | 2,23x | 30,5% | **Bull case.** Multiple expansion + silny growth. |

**Zabójca dealu:** Najgorsza kombinacja to **0% growth + 8x exit** — ale nawet **0% growth + 9x exit** daje tylko 11,6% IRR. **Deal umiera wszędzie tam, gdzie EBITDA CAGR < 3% LUB exit multiple < 9x.**

---

## 4. PRÓG OPLACALNOŚCI — DEAL WORKS / DEAL DIES

| Parametr | ✅ Deal works | ⚠️ Margines | ❌ Deal dies | Warunek źródłowy |
|---|---|---|---|---|
| **Entry EV/EBITDA** | ≤ 8,5x | 8,5–9,0x | > 9,0x | Przy 713 mln EBITDA: 8,5x = 6 061 mln EV → equity 3 081 mln. Premium ~24% (cena ~57 USD). Powyżej 9,0x equity check rośnie do 3 260 mln i IRR przy 9x exit spada poniżej 15%. |
| **Entry premium** | ≤ 25% | 25–30% | > 30% | Premium 25% → cena 57,80 USD, equity 3 113 mln. Premium 30% → 60,11 USD, equity 3 237 mln. Różnica 124 mln = ~4,7 pp IRR. |
| **Exit multiple** | ≥ 9,0x | 8,5–9,0x | < 8,5x | Engine: private market 9–11x. Przy 9x i CAGR 3% → IRR 17,7%. Przy 10x → 24,3%. Poniżej 8,5x: deal nie pokonuje hurdle 20% przy żadnym CAGR. |
| **EBITDA CAGR** | ≥ 3% | 2–3% | < 2% | Synergies AMS (92 mln run-rate) + QL footprint savings. Bez synergii: organic ~1% = deal dies. Z 70% realization synergii: +64 mln rocznie = ~9% growth Year 1, dekajerujący do ~3% Year 3. |
| **Cash conversion** | ≥ 55% | 45–55% | < 45% | Obecnie 42%. Poprawa do 55% = FCF +90 mln/rok = dodatkowy deleveraging 270 mln w 3 lata = ~0,4x turnu. Poniżej 45%: FCF sweep nie wystarczy, deleveraging się wydłuża. |
| **Deleveraging Y3** | ≤ 3,5x | 3,5–4,0x | > 4,0x | Przy base case (3% CAGR, 100% sweep): Y3 = 3,5x. Powyżej 4,0x: equity jest option, nie compounder. |
| **AMS synergies** | ≥ 60 mln run-rate | 45–60 mln | < 45 mln | 60 mln = 8,4% wzrostu EBITDA. Poniżej 45 mln: PF EBITDA < 666 mln, leverage > 4,5x, deleveraging wymaga asset sale. |
| **Asset sale (BAS?)** | Tak, ≥ 1,2 mld | 1,0–1,2 mld | Brak dealu | Sprzedaż BAS za 1,2 mld → net debt −1,2 mld → leverage natychmiast spada do ~3,3x. Bez dealu: deleveraging organiczny wymaga 4+ lat. |
| **Katalizator** | Market check → deal | Proxy fight → governance | Brak żadnego | Engine: „trzy przerwane workstreamy." Bez katalizatora board może hold-ować 5 lat bez presji. |

---

## 5. CENA WEJŚCIA PRZY RISK-ADJUSTED IRR ≥ 20%

### Metodyka

Szukamy ceny offer per share, przy której **risk-adjusted IRR ≥ 20%** w horyzoncie 3 lat.

**Risk adjustment:** Prawdopodobieństwo realizacji base case (3% CAGR, 9x exit) = 50%. Bear case (0% CAGR, 8x exit) = 25%. Bull case (6% CAGR, 10x exit) = 25%.

**Risk-adjusted MOIC** = 0,25 × MOIC_bear + 0,50 × MOIC_base + 0,25 × MOIC_bull

### Obliczenia przy różnych cenach offer

**Stałe parametry:** Shares 53,85 mln, net debt 2 980 mln, EBITDA 713 mln, dług 5,0x = 3 566 mln, equity = EV − 3 566.

| Cena offer | Premium | Equity check | EV | Entry EV/EBITDA |
|---|---|---|---|---|
| 46,24 | 0% | 2 490 | 5 470 | 7,7x |
| 50,00 | 8,1% | 2 693 | 5 673 | 8,0x |
| 53,00 | 14,6% | 2 854 | 5 834 | 8,2x |
| 55,00 | 18,9% | 2 962 | 5 942 | 8,3x |
| 57,00 | 23,3% | 3 070 | 6 050 | 8,5x |
| 60,11 | 30,0% | 3 237 | 6 217 | 8,7x |

**Przy każdym equity checku:** dług = 3 566 mln (stały), FCF sweep identyczny jak w sekcji 2 (bo EBITDA i interest nie zależą od equity checku — interest zależy od długu, FCF od EBITDA/capex/tax).

**Exit equity Y3** = Exit multiple × EBITDA Y3 − Net debt Y3

| Scenariusz | EBITDA Y3 | Debt Y3 | Exit 8x | Exit 9x | Exit 10x |
|---|---|---|---|---|---|
| Bear (0%, 8x) | 713 | 2 734 | 2 970 | — | — |
| Base (3%, 9x) | 779 | 2 689 | — | 4 322 | — |
| Bull (6%, 10x) | 849 | 2 572 | — | — | 5 918 |

**Risk-adjusted exit equity:**

RA_exit = 0,25 × 2 970 + 0,50 × 4 322 + 0,25 × 5 918 = 742,5 + 2 161 + 1 479,5 = **4 383 mln**

**RA IRR** przy różnych equity checkach:

| Equity check | RA MOIC | RA IRR (3 lata) |
|---|---|---|
| 2 490 (0% prem.) | 1,76x | **20,7%** |
| 2 693 (8,1%) | 1,63x | **17,7%** |
| 2 854 (14,6%) | 1,54x | **15,4%** |
| 2 962 (18,9%) | 1,48x | **13,9%** |
| 3 070 (23,3%) | 1,43x | **12,6%** |
| 3 237 (30,0%) | 1,35x | **10,5%** |

### Cena graniczna

Przy RA IRR = 20%: equity check = 4 383 / (1,20)^3 = 4 383 / 1,728 = **2 536 mln**

→ Cena per share = 2 536 / 53,85 = **47,09 USD**

→ Premium = 47,09 / 46,24 − 1 = **+1,8%**

### Weryfikacja i uzasadnienie

| Parametr | Wartość |
|---|---|
| **Cena wejścia (risk-adjusted IRR ≥ 20%)** | **~47 USD** |
| Premium do 46,24 | ~1,6% |
| EV | ~5 516 mln |
| Entry EV/EBITDA | 7,7x |
| Equity check | ~2 536 mln |

**Dlaczego tak niska?**

1. **Dług 5,0x EBITDA jest stały** — FCF sweep generuje deleveraging niezależnie od equity checku. Ale przy niskim entry premium, equity check jest minimalny, więc MOIC jest wysoki.

2. **Risk adjustment obniża bull case** — bez 30% premium nie ma dealu (board odrzucił BAS za 9–10x, więc whole company premium będzie ≥ 25%). To oznacza, że **przy realnym premium 25–30%, RA IRR spada do 10–13%** — czyli deal **nie spełnia hurdle 20% na risk-adjusted basis przy standardowym premium**.

3. **Jedyna droga do 20% IRR z realnym premium:**
   - **Exit 10x** (Engine: private market 9–11x) + **CAGR 3%** → IRR 24,3% przy premium 30%
   - **Asset sale BAS za 1,2–1,4 mld** natychmiast deleveraging → net debt Y3 spada o ~1,2 mld → exit equity rośnie o 1 200 mln → MOIC +0,45x → IRR +5 pp
   - **Kombinacja:** premium 25% + BAS sale + exit 9x → IRR ~22%

### Werdykt

| Scenariusz | IRR | MOIC | Hurdle 20%? |
|---|---|---|---|
| **Cena 47 USD, bez premium, RA** | 20,7% | 1,76x | ✅ Ale premium ~2% = **deal się nie zrobi** |
| **Cena 60 USD (30% prem.), exit 9x, CAGR 3%** | 17,7% | 1,63x | ❌ Tuż pod |
| **Cena 60 USD, exit 10x, CAGR 3%** | 24,3% | 1,92x | ✅ Wymaga multiple expansion |
| **Cena 60 USD + BAS sale 1,2 mld + exit 9x** | ~22% | ~1,85x | ✅ Wymaga asset sale |
| **Cena 55 USD (19% prem.), exit 9x, CAGR 3%** | ~14% | ~1,48x | ❌ Nie działa |
| **Cena 55 USD + BAS sale + exit 9x** | ~19% | ~1,70x | ⚠️ Na granicy |

### Wniosek końcowy

**Deal na FUL działa przy IRR ≥ 20% tylko jeśli jednocześnie:**

1. Entry premium ≤ 25% (cena ≤ ~58 USD)
2. Exit multiple ≥ 9,5x (Engine private market comps)
3. EBITDA CAGR ≥ 3% (synergies AMS + QL)
4. Asset sale segmentu (BAS) za ≥ 1,2 mld jako akcelerator deleveragingu

**Bez asset sale:** potrzebne jest exit ≥ 10x lub CAGR ≥ 6% — czyli multiple expansion do premium M&A levels LUB silny organic growth. Przy 42% konwersji EBITDA→CFO i leverage 4,0x, **rynek ma prawo wyceniać FUL na 7,7x, bo EBITDA nie jest cash** — i discount jest zasłużony. PE buyer pokonuje to tylko przez **operational improvement (konwersja → 55%+) + portfolio optimization (BAS sale) + multiple arbitrage (buy 8,5x, exit 10x)**.

**Rekomendowana cena wejścia z safety marginem:** **52–55 USD** (premium 12–19%), pod warunkiem committed BAS asset sale w strukturze dealu. Powyżej 58 USD bez asset sale — deal nie pokonuje hurdle.