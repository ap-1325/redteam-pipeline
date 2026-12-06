<!-- STAGE 02 (forensic) | finish: stop | completion_tokens: 8129 | prompt_tokens: 9414 | 49.6s | 2026-12-06 02:50 -->

# H.B. FULLER (NYSE: FUL) — FORENSYCZNY RAPORT RED FLAGÓW

**Data raportu:** 2026-12-06 | **Analityk:** Forensic Accounting Desk
**Status:** Pre-proxy fight (okno nominacji 17.12.2026 – 16.01.2027)

---

## CZĘŚĆ I: RED FLAGI (13 zidentyfikowanych)

---

### 🔴 RED FLAG #1 — KONWERSJA EBITDA→CFO NA POZIOMIE 42%

**FAKT:** Adjusted EBITDA FY2025 = 620,7 mln USD. Cash flow operacyjny = 263 mln USD. Konwersja = **42,4%**. Benchmark dla chemii specjalistycznej: 60–80%. Luka: **~358 mln USD** niewygenerowanego cash flow przy deklarowanej EBITDA.

**HIPOTEZA:** Spółka raportuje EBITDA, która w dużym stopniu nie zamienia się w gotówkę. Albo NWC absorbuje kapitał obrotowy (rosnące zapasy/receivables), albo add-backi w adjusted EBITDA są agresywne, albo jedno i drugie. Przy pro forma długiem 2,98 mld USD i leverage 4,0x, konwersja na poziomie 42% oznacza, że **realna zdolność deleveragingu jest o połowę niższa niż sugeruje headroom EBITDA**.

**WERYFIKACJA DD:**
1. 10-K FY2025: cash flow statement — rozbić CFO na: net income + D&A + add-backi + ΔNWC. Zidentyfikować ile mln pochodzi z ΔNWC.
2. Porównać konwersję EBITDA→CFO za FY2023, FY2024, FY2025 — trend.
3. Reconciliation adjusted EBITDA (non-GAAP): jakie add-backi, ile каждого. Szukać pozycji typu "restructuring charges," "transaction costs," "footprint rationalization" — te mogą się powtarzać co roku (recurring non-recurring).
4. Capex FY2023–FY2025 → obliczyć FCF i spread FCF/EBITDA.

---

### 🔴 RED FLAG #2 — NWC +130 BPS PRZY FLAT ORGANIC

**FAKT:** NWC = 15,8% annualizowanego przychodu, **+130 bps y/y**. Organic growth = +0,8% (pricing +0,8%, volume −0,8%). Revenue spadł o 2,7% nominalnie (po odjęciu divestycji Flooring: +1,8%). NWC rośnie szybciej niż przychód w sytuacji, gdzie volume nie rośnie.

**HIPOTEZA:** Rosnące NWC przy spadającym volume i flat organic to klasyczny wzorzec **kanibalizacji gotówki**: albo zapasy rosną bo sprzedaż nie idzie tak jak planowana (build ahead, potem write-down), albo receivables się wydłużają (customer payment terms), albo skracają się payables (supplierzy żądają płatności). Każdy z tych scenariuszy oznacza, że **jakość zysku jest gorsza niż wygląda na pierwszy rzut oka**. Przy chemii specjalistycznej NWC +130 bps to ok. **45 mln USD** dodatkowego kapitału pochłoniętego operacyjnie — to ~7% CFO.

**WERYFIKACJA DD:**
1. 10-K: DSO, DIO, DPO per year-end FY2024 vs FY2025. Która komponenta rośnie najszybciej?
2. Segment-level NWC (jeśli footnote segmentowy ujawnia — rzadkie, ale sprawdzić).
3. Inventory reserve / write-down history — czy są obniżki wartości zapasów w FY2025?
4. Aging receivables — % >90 dni vs prioryear.

---

### 🔴 RED FLAG #3 — Q4 HHC: MARŻA +380 BPS PRZY ORGANIC −1,8%

**FAKT:** Segment HHC (największy, 45% przychodu) w Q4 FY2025: organic revenue **−1,8%**, ale EBITDA **+~30% y/y**, marża **17,5% (+380 bps)**. Dla pełnego roku HHC: revenue +0,3%, EBITDA −0,6%, marża −20 bps. Q4 odwraca cały roczny trend.

**HIPOTEZA:** Trzy możliwości:

(a) **Footprint rationalization z Quantum Leap** uderzył w koszty Q4 — ale przy tym, że pełny rok pokazuje −20 bps, to oznacza, że Q4 musiał mieć jednorazowy benefit lub przesunięcie kosztów do innych kwartałów.

(b) **Timing kosztów restrukturyzacyjnych** — koszty QI zamknięte lub zaklasyfikowane jako "adjusted" (poza EBITDA), a oszczędności już w EBITDA. To **manipulacja timingowa**: koszty po jednej stronie, oszczędności po drugiej.

(c) **Mix shift** — wyższomarżowe produkty/niezależnie od volume (healthcare mix > hygiene mix). Możliwe, ale +380 bps w jednym kwartale to bardzo dużo.

**WERYFIKACJA DD:**
1. Transcript Q4 FY2025 call — co management mówi o driverach marży HHC. Czy jest kwantyfikacja "of which" footprint, mix, pricing?
2. Quarterly seasonality HHC marży — czy Q4 historycznie jest najsilniejszy? Jeśli tak, +380 bps jest mniej imponujące. Jeśli nie — anomaly.
3. Restructuring note w 10-K: ile kosztów QL przypada na Q4 FY2025, jak zaklasyfikowane (COGS vs. SG&A vs. below EBITDA line).
4. EBITDA bridge HHC Q4 FY25 vs Q4 FY24 — rozbić na volume, price, cost, mix.

---

### 🔴 RED FLAG #4 — SEGMENT RECAST: EA TRACI LINIE, BAS ZYSKUJE — KOMPAROWALNOŚĆ ZABURZONA

**FAKT:** Od FY2025 segment BAS powstał z **reklassyfikacji** — Insulated Glass, Woodworking, Composite przesunięte z EA do BAS. Corporate Unallocated miało 156,7 mln rev w FY2024 (North America Flooring), przeniesione do Corp przy sprzedaży. EA: revenue FY25 = 1 061,8 mln, marża 22,2% (+230 bps). BAS: revenue FY25 = 860,0 mln, marża 15,6%.

**HIPOTEZA:** Recast segmentów jest **standardowym narzędziem kosmetologii**: jeśli EA miał niższomarżowe linie (woodworking, composite), przeniesienie ich do BAS ** sztucznie podnosi marżę EA**. EA z marżą 22,2% wygląda jak premium segment; BAS z 15,6% jak drag. Ale czy to realna poprawa, czy efekt przesunięcia granic?

Drugie: Corporate Unallocated miało 14,4 mln EBITDA w FY2024 → 6,3 mln w FY2025. Skok z 593,9 mln EBITDA segmentów do 620,7 mln (+4,5%) — ale **bez Corp** w FY2025, segmenty same w sobie generują 620,7 mln vs. 579,5 mln (593,9 − 14,4) w FY2024. To **+7,1% growth segment-level**, nie +4,5%. Spółka raportuje +4,5% — ale **Corporate drag maskuje rzeczywistą dynamikę segmentów**.

**WERYFIKACJA DD:**
1. 10-K FY2025 segment note: recast bridge — przychód i EBITDA EA/BAS przed i po recast (pro forma FY2024 restated vs. as-reported).
2. Czy EA marża +230 bps przetrwałaby recast? Jeśli EA as-reported (bez przesuniętych linii) miał +150 bps, to połowa wzrostu to efekt redefinicji.
3. BAS z liniami Insulated Glass/Woodworking/Composite — czy te linie mają wyższą czy niższą marżę niż organic BAS? Jeśli niższą, BAS jest "obciążony" przez reclass, co Board wykorzystuje do argumentu, że BAS jest wart więcej "po odseparowaniu."

---

### 🔴 RED FLAG #5 — ADJUSTED EPS +10,4% VS. EBITDA +4,5% — SZCZELINA 590 BPS

**FAKT:** Adjusted EPS FY2025 = 4,24 USD (+10,4% y/y). Adjusted EBITDA = 620,7 mln (+4,5%). Spread = **590 bps**. Net income reported = 152 mln. Implikowany weighted avg diluted shares: ~55,3 mln. Adjusted net income implikowany: ~234 mln USD.

**HIPOTEZA:** Skok EPS >> EBITDA oznacza, że **poniżej linii EBITDA coś pracuje na korzyść akcjonariuszy**: buybacki zmniejszają liczbę akcji, lub niżej opodatkowane koszty finance, lub jednorazowe pozycje poniżej EBITDA. Ale factsheet **nie podaje share count ani buyback amount** — to GAP krytyczny. Jeśli buybacki były finansowane długiem (a leverage rośnie), to spółka **pożyczka kupuje EPS** — czyli EPS rośnie, ale jakość zysku spada.

**WERYFIKACJA DD:**
1. 10-K: weighted average diluted shares FY2024 vs. FY2025 — ile akcji zniknęło.
2. Cash flow statement: share repurchase line — ile mln USD wydane na buybacki.
3. Interest expense FY2024 vs. FY2025 — czy nie rośnie szybciej niż dług (co by oznaczało, że buyback nie był debt-funded).
4. Timing buybacków vs. kurs akcji — kupowały na górze czy dole?

---

### 🟠 AMBER FLAG #6 — FCF SPAŁ 3 LATA Z RZĘDU PRZY ROSNĄCEJ ADJUSTED EBITDA

**FAKT:** FCF maleje 3 lata z rzędu (davemanuel.com, 11.2026). Adjusted EBITDA rośnie (+4,5% FY25). CFO = 263 mln. Capex — nieznany (GAP).

**HIPOTEZA:** Spółka raportuje rosnącą rentowność (EBITDA +130 bps marży), ale **cash z tego nie zostaje**. Trend 3-letniego spadku FCF przy rosnącej EBITDA to **divergencja narracji vs. cash**. Możliwe przyczyny: (a) rosnący capex na Quantum Leap / footprint rationalization, (b) NWC drag (patrz Flag #2), (c) rosnące koszty restrukturyzacji (cash, nie add-back), (d) wyższe podatki.

**WERYFIKACJA DD:**
1. 10-K FY2023–FY2025: capex, ΔNWC, cash restructuring — full bridge EBITDA→FCF.
2. Czy capex rośnie? Jeśli tak, czy jest maintenance czy growth? Growth capex na co — AMS integration?
3. Cash restructuring charges — ile реально wpłaciło spółka na footprint rationalization vs. ile add-backuje.

---

### 🟠 AMBER FLAG #7 — BOARD ODRZUCIŁ 2 OFERTY BEZ PEŁNEGO DD — "LACKS FINANCING DETAILS" JAKO ARGUMENT

**FAKT:**
- **24.08.2026:** Board odrzuca BAS 1,1–1,2 mld USD. Argumenty: "materially undervalues BAS," "ignores growth prospects," **"lacks financing details,"** dis-synergies (30+ plantów).
- **12.08.2026** (8 dni wcześniej): Ancora publikuje propozycję **all-cash, bez financing contingency**, gotówka podwyższona po DD.
- **19.10.2026:** Board odrzuca BAS 1,2–1,4 mld USD. "Modest offer price increase does not adequately capture value."

**HIPOTEZA:** Argument "lacks financing details" przy **all-cash offer bez contingency** jest **słabym argumentem prawnym** — sugeruje, że board szukał pretekstu, nie realnego uzasadnienia. Ancor miał committed capital i gotowość do podwyższenia gotówki po DD. To podważa tezę o rzetelności processu odrzucenia.

Drugie: Board bronił BAS danymi **Q2** (organic +6%, EBITDA +10%), ale **Q4 BAS organic −4,8%, EBITDA −7%, marża −60 bps**. Board argumentował siłą segmentu, który **w tym samym roku się załamał**. Albo board nie miał aktualnych danych, albo celowo cytował najlepszy kwartał.

**WERYFIKACJA DD:**
1. Pełne 8-K z rejection letters (24.08 i 19.10) — czy jest DCF, comps, fairness opinion?
2. Board minutes (jeśli ujawnione w proxy fight) — kiedy board po raz pierwszy widział Q3/Q4 dane BAS?
3. Czy board przeprowadził jakikolwiek market check przed odrzuceniem, czy tylko odrzucił in-house?
4. "Select market segments" market check — które segmenty? Jeśli nie BAS, to co board planuje sprzedać?

---

### 🟠 AMBER FLAG #8 — INSIDER BUYING 1,15 MLN USD TUŻ PO LIŚCIE ENGINE O BRAKU INSIDERÓW

**FAKT:** 28.09–07.10.2026: **8 niezależnych directorów + 1 executive** kupuje akcje łącznie za ~1,15 mln USD. Engine Capital w liście z 14.08.2026 krytykował **zerowe insider ownership**. Cena zakupu: ~46 USD (około tego poziomu). Market cap: 2,49 mld. Insider stake: **~0,05% market cap**.

**HIPOTEZA:** To **reactive buying, nie conviction buying**. Sygnał jest jasny: "board usłyszał krytykę i kupił, żeby zamknąć temat." Ale:

- 1,15 mln USD na 9 osób = **~128 000 USD/osobę** — to nie jest "skin in the game," to **symbolic gesture**.
- Timing: tuż po publicznym liście Engine, **przed** drugą ofertą Ancory (19.10) — board kupuje, zanim podniesie poprzeczkę.
- Brak sprzedaży po stronie insiderów nie jest signal (nikt nie miał).

**WERYFIKACJA DD:**
1. Form 4 filings: kto konkretnie kupił, ile akcji, po jakiej cenie, czy ktoś z boardu ma historię wcześniejszych zakupów.
2. Czy jest 10b5-1 plan (pre-scheduled) czy discretionary open market?
3. Insider selling w ciągu 12 miesięcy przed — ktoś sprzedawał?

---

### 🟠 AMBER FLAG #9 — KOSZTY RESTRUKTURYZACJI QUANTUM LEAP — "RECURRING NON-RECURRING"

**FAKT:** Quantum Leap trwa równolegle z integracją AMS i deleveragingiem. Program obejmuje footprint rationalization + penetration product lines. Corporate Unallocated EBITDA spadł z 14,4 do 6,3 mln — ale **skąd spadek**: oszczędności czy redefinicja?

**HIPOTEZA:** Restrukturyzacyjne programy w chemii mają tendencję do **trwania 2–3 razy dłużej niż deklaruje management** i do generowania kosztów, które są **cyklicznie add-backowane** z adjusted EBITDA. Jeśli QL trwa od FY2024 i będzie trwał przez FY2026–27, to koszty są **recurring** — a ich add-back z adjusted EBITDA **przewartościowuje** rentowność.

Szczególnie: BAS dzieli 30+ plantów z resztą grupy. Footprint rationalization BAS = zamknięcie/migracja zakładów, które obsługują też HHC i EA. To oznacza, że **oszczędności QL w BAS mogą być kosztem dla HHC/EA** (koszty transformacji, TSA, logistics).

**WERYFIKACJA DD:**
1. 10-K: restructuring note — cumulative charges to date, budget, timeline.
2. Ile z kosztów QL trafiło do adjusted EBITDA add-back vs. COGS/SG&A (below-the-line).
3. Cash vs. non-cash restructuring charges — ile z 620,7 mln EBITDA to "paper" savings.
4. Segment-level QL costs — ile przypada na BAS, ile na HHC, ile na EA.

---

### 🟡 YELLOW FLAG #10 — BOARD BRONI BAS DANMI Q2, RYNEK POKAZUJE Q4 — SELEKTYWNE CYTOWANIE

**FAKT:** Board rejection letter (24.08.2026) cytuję: **BAS Q2 organic +6%, EBITDA +10%**. Ale BAS Q4 FY2025: **organic −4,8%, EBITDA −7%, marża −60 bps**. Pełny rok BAS: revenue +0,4%, EBITDA +0,6%, marża +10 bps.

**HIPOTEZA:** Board **wybrał najlepszy kwartał** do uzasadnienia wartości BAS. Q2 był dobry, Q4 złamany. Jeśli board argumentował na podstawie Q2 w sierpniu 2026, to albo:
- Q2 FY2026 (rok obrotowy 2026) był innym kwartałem niż Q2 FY2025 — ale board powinien był mieć dostęp do Q3/Q4 FY2025 jako historycznych danych,
- board celowo prezentował **narrative peak** segmentu, ignorując trend.

To **pattern management communication** — nie oszustwo, ale **asymetria informacji** na korzyść boardu vs. potencjalny nabywca.

**WERYFIKACJA DD:**
1. BAS quarterly revenue/EBITDA/marża — ostatnie 8 kwartałów. Czy Q2 był outlierem?
2. BAS pipeline / backlog na Q3/Q4 2025 — czy board wiedział o pogorszeniu?
3. Q2 FY2026 vs Q2 FY2025 — board cytował Q2 2026 czy 2025?

---

### 🟡 YELLOW FLAG #11 — CORPORATE UNALLOCATED: 156,7 MLN REV → 0 — MASKOWANIE DRAGU

**FAKT:** Corporate Unallocated w FY2024: **156,7 mln rev, 14,4 mln EBITDA** (North America Flooring). W FY2025: **0 rev, 6,3 mln EBITDA** (koszty centrali). Sprzedaż Flooring zlikwidowała linię przychodową Corp.

**HIPOTEZA:** Corp Unallocated z 14,4 mln EBITDA w FY2024 do 6,3 mln w FY2025 = **spadek o 8,1 mln**. Ale to **nie oszczędność** — to **efekt sprzedaży Flooring** (bo Corp EBITDA zawierał results Flooring). Pytanie: **gdzie podział 14,4 mln?** Jeśli 10 mln to Flooring EBITDA (który zniknął), a 4,4 mln to central costs (które spadły o 2 mln), to realna central cost saving = 2 mln. Ale jeśli central costs spadły o 8 mln (bo Corp EBITDA = same central costs + Flooring), to **Flooring był EBITDA-positive i jego sprzedaż pogorszyła group EBITDA** — co board ukrywa, bo "sprzedaliśmy rentowny biznes."

**WERYFIKACJA DD:**
1. 10-K FY2024: Corporate Unallocated breakdown — Flooring EBITDA vs. central costs.
2. Disposal gain/loss na Flooring — ile spółka otrzymała, jaki byl multiple.
3. Stranded costs — ile kosztów centrali przypadało na Flooring i czy truly zniknęły.

---

### 🟡 YELLOW FLAG #12 — GROSS MARGIN REPORTED VS. ADJUSTED: SPREAD 60 BPS

**FAKT:** Gross margin FY2025: reported 31,1%, adjusted 31,7%. Spread = **60 bps**. Przy revenue 3 473,6 mln, 60 bps = **~20,8 mln USD** kosztów ujętych w COGS, które management **exkluduje**.

**HIPOTEZA:** 20,8 mln USD to add-backi do COGS — najprawdopodobniej: amortyzacja aktywów nabytych (AMS?), restrukturyzacyjne write-downy zapasów, lub transaction costs. Jeśli to **recurring amortyzacja** z M&A (które rośnie z AMS), to adjusted gross margin **systematycznie zawyża** rentowność.

**WERYFIKACJA DD:**
1. 10-K: COGS add-back reconciliation — co dokładnie wchodzi w spread.
2. Pro forma gross margin po AMS — czy spread się powiększy (więcej amortyzacji).

---

### 🟡 YELLOW FLAG #13 — AKCJONARIAT AKTYWISTYCZNY 5,5% PRZY BRAKU OTHER LONG-TERM HOLDERS

**FAKT:** Ancora 3,82% + Engine ~1,66% = **~5,5%**. Ancor ma 13F book ~2 200 pozycji (index-sized fund, więc FUL jest celowy). Engine deklaruje ~2%, ale 13F pokazuje 1,66% — spread sugeruje, że **Engine buduje pozycję po 30.09.2026** (quarter-end).

**HIPOTEZA:** Przy akcji −28% od czerwca i market cap 2,49 mld, aktywistyczny stake 5,5% oznacza, że **long-only institutionals wyjeli lub nie są obecni**. Engine krytykował brak insider ownership — ale problem jest szerszy: **brak anchor investorów** po stronie buy-side. To wyjaśnia, dlaczego cena spadła do 46,24 USD mimo podwójnego odrzucenia oferty — **nikt nie bronił pozycji**.

**WERYFIKACJA DD:**
1. 13F/13G screening: top-20 holderów na 30.09.2026 vs. 30.06.2026 — kto wyszedł, kto wszedł.
2. Insider ownership po zakupach 28.09–07.10: Form 4 aggregate — ile % share outstanding.
3. Short interest — czy jest wysoki?

---

## CZĘŚĆ II: RANKING

| # | Flag | Kolor | Waga | Uzasadnienie |
|---|---|---|---|---|
| 1 | **Konwersja EBITDA→CFO 42%** | 🔴 RED | **Krytyczna** | 358 mln USD luki cash. Przy 4x leverage to nie jest detail — to **istota thesis short/long**. Jeśli konwersja nie rośnie po AMS, deleveraging plan (4x→2,5x) wymaga asset sales lub agresywnych synergies. Ta flaga determinuje, czy FUL jest buyable na standalone. |
| 2 | **NWC +130 bps** | 🔴 RED | **Krytyczna** | Driver flagi #1. Jeśli NWC rośnie structurally (nie cyklicznie), FCF jest permanentnie niższy niż EBITDA sugeruje. ~45 mln USD rocznie absorbowane. |
| 3 | **Q4 HHC marża +380 bps** | 🔴 RED | **Wysoka** | Największy segment w portfolio. +380 bps przy organic −1,8% **bez oczywistego wyjaśnienia** to anomaly, które musi być albo footprint savings, albo timing kosztów. Jeśli to drugie — Q4 HHC jest **przewartościowany**, a run-rate marża niższa. |
| 4 | **Segment recast** | 🔴 RED | **Wysoka** | Zaburza komparowalność EA vs BAS. EA marża +230 bps może być w części efektem redefinicji. Kluczowe dla wyceny segmentów przy market checku — board argumentuje na bazie recast, nie jak-reported. |
| 5 | **Adj EPS +10,4% vs EBITDA +4,5%** | 🔴 RED | **Wysoka** | 590 bps spread. Jeśli buybacki debt-funded, spółka pożyczka kupuje EPS. Q4 adj EPS +39,1% wygląda jeszcze mocniej. Bez share count i buyback data — **blind spot**. |
| 6 | **FCF 3 lata w dół** | 🟠 AMBER | **Wysoka** | Trend potwierdzający flagi #1 i #2. Nie jest to independent red flag, ale **koniunkcja** EBITDA↑ + FCF↓ = divergencja narracji vs. cash. |
| 7 | **Board odrzucił 2 oferty** | 🟠 AMBER | **Wysoka** | "Lacks financing details" przy all-cash offer = weak argument. Q2 dane przy zaamanym Q4 = selektywność. Rynek nie nagrodził (−28%). Fiduciary duty question otwiera proxy fight. |
| 8 | **Insider buying 1,15 mln** | 🟠 AMBER | **Średnia** | Reactive, symbolic. 0,05% market cap. Ale timing (tuż po liście Engine) i fakt, że **8 directorów** kupiło, sugeruje board awareness, że governance gap jest realny. |
| 9 | **Koszty Quantum Leap** | 🟠 AMBER | **Średnia** | Ryzyko "recurring non-recurring." 30+ współdzielonych plantów BAS = złożoność. Ale bez danych o cumulative charges — hipoteza, nie dowód. |
| 10 | **Board broni BAS Q2 danymi** | 🟡 YELLOW | **Średnia** | Selektywne cytowanie. Ale Q2 FY2026 ≠ Q2 FY2025 — board mógł cytować świeższe dane. Wymaga weryfikacji kwartału. |
| 11 | **Corp Unallocated 156,7→0** | 🟡 YELLOW | **Niska-śr.** | Większość efektu to sprzedaż Flooring. Ale breakdown Flooring vs. central costs jest potrzebny do oceny, czy地板ing był EBITDA-dilutive. |
| 12 | **Gross margin spread 60 bps** | 🟡 YELLOW | **Niska** | ~20,8 mln USD. Standardowy spread dla chemii ze strukturą M&A. Ale warto zobaczyć co to. |
| 13 | **Aktywistyczny stake 5,5%** | 🟡 YELLOW | **Niska** | Kontekstowy, nie forensyczny. Ale potwierdza, że buy-side nie broni pozycji. |

---

## CZĘŚĆ III: PYTANIA DO AUDYTA WEWNĘTRZNEGO

Pięć pytań skonstruowanych tak, żeby odpowiedź — niezależnie od kierunku — ujawniła najwięcej:

---

**PYTANIE 1: Proszę rozbicią cash flow operacyjny FY2025 na komponenty: net income, D&A, deferred taxes, stock-based compensation, ΔNWC (z rozbiciem na AR, inventory, AP), inne. Który komponent NWC explainuje +130 bps wzrostu, i czy ten trend jest widoczny na poziomie segmentowym?**

*Co ujawnia odpowiedź:* Jeśli inventory = główny driver → build-ahead problem (sprzedaż nie nadąża za produkcją). Jeśli AR → customer payment terms się wydłużają (presja na pricing power). Jeśli AP → supplierzy skracają terms (presja na płynność). Segment-level breakdown pokaże, czy problem jest skonsolidowany czy siedzi w BAS (cyklicznym, z dłuższym cyklem sprzedaży).

---

**PYTANIE 2: W reconciliation adjusted EBITDA z 620,7 mln — proszę o listę wszystkich add-backów z wartościami za FY2023, FY2024, FY2025. Które pozycje powtarzają się w więcej niż 2 latach? Jaka część kosztów Quantum Leap została zadd-backowana, a jaka obciąża reported P&L?**

*Co ujawnia odpowiedź:* Jeśli "restructuring charges" appearing w 3 latach → to **recurring cost ukryty jako non-recurring**, i adjusted EBITDA jest zawyżona o te kwoty. Jeśli QL costs mostly below-the-line → EBITDA jest "czysta." Jeśli mostly above-the-line → Q4 HHC marża +380 bps jest jeszcze bardziej anomalna (bo koszty QL nie były w segment EBITDA).

---

**PYTANIE 3: Board odrzucił dwie oferty na BAS (1,1–1,2 mld i 1,2–1,4 mld). Czy w materiałach przygotowanych przez doradców finansowych (lub in-house) jest DCF BAS lub comps-based valuation? Jaki discount rate, terminal growth, i jakie synergies/TSA costs założono? Czy BAS standalone EBITDA uwzględnia pełne koszty shared facilities, czy only direct costs?**

*Co ujawnia odpowiedź:* Jeśli BAS standalone EBITDA = 134 mln **bez allocated corporate overhead** → realna EBITDA po stand-alone costs jest niższa, i multiple 8,2–10,4x jest w rzeczywistości **wyższy** niż wygląda. Jeśli board nie miał DCF → odrzucenie bez wyceny = governance failure. Jeśli DCF pokazuje value > 1,4 mld → board miał rację. Jeśli DCF < 1,4 mld → board odrzucił premium bez powodu.

---

**PYTANIE 4: Proszę o bridge adjusted EPS FY2024→FY2025: ile punkrcent wzrostu EPS pochodzi z (a) wzrostu EBITDA, (b) zmiany effective tax rate, (c) finance costs, (d) reduction in diluted share count (buyback), (e) inne. Jaka była łączna wartość buybacków FY2025 i skąd pochodziła gotówka — CFO, dług, czy asset sales?**

*Co ujawnia odpowiedź:* Jeśli >50% wzrostu EPS to buyback → spółka **finansuje EPS długiem**, a nie operacyjną poprawą. Jeśli buyback z CFO → lepiej, ale CFO to tylko 263 mln, więc buyback musiał być mały lub częściowo debt-funded. Q4 adj EPS +39,1% bez danych o buybacku wygląda na **red flagę w amplifikacji**.

---

**PYTANIE 5: Segment recast od FY2025 — proszę o pro forma bridge EA i BAS: revenue i EBITDA dla każdego segmentu w (a) starym podziale, (b) nowym podziale, dla FY2024. Które linie przesunięto, jaki był ich przychód i marża? Czy EA marża +230 bps przetrwałaby restatement na starym perimeter?**

*Co ujawnia odpowiedź:* Jeśli przesunięte linie (Insulated Glass, Woodworking, Composite) miały marżę ~12–14% (poniżej EA average 22%), to EA marża zyskała na redefinicji — i **realna poprawa to może +150 bps, nie +230**. Jeśli przesunięte linie miały marżę ~20%+, to BAS jest "obciążony" i board ma argument, że BAS jest wart więcej po czystym wydzieleniu. To pytanie **definiuje, kto jest ofiarą i kto beneficjentem recast**.

---

## SYNTEZA

**Teza forensyczna w jednym zdaniu:** H.B. Fuller raportuje EBITDA rosnącą o 4,5%, marżę +130 bps, i adjusted EPS +10,4% — ale **42% konwersji na cash, NWC rosnące +130 bps, FCF spadający 3 lata, segment recast zaburzający komparowalność, i buyback prawdopodobnie debt-funded** — co razem oznacza, że **raportowana rentowność jest w dużej mierze nie-konwertowalna na gotówkę, a deleveraging plan (4x→2,5x) ma więcej wspólnego z asset sales niż z operacyjnym FCF**.

Board odrzucił BAS za 1,2–1,4 mld, argumentując wzrostem i potencjałem. Ale BAS Q4 organic −4,8%, EBITDA −7%, a rynek wycenia całą spółkę na 7,7x pro forma. Jeśli BAS standalone jest wart 8,5–10x (jak chciała Ancora), to **board gra o 200–400 mln USD premium** — przy jednoczesnym deleveragingu, który **bez BAS wymaga albo asset sale innego segmentu, albo synergies, które nie są jeszcze dowiedzione**.

Market check "select market segments" do końca 2026 to **karta zwrócona**: albo board znajdzie lepszego buyer niż Ancora, albo przyzna się, że odrzucenie BAS było błędem — ale przy oknie proxy fight 17.12 i guidance FY2027 w styczniu, **czas gra przeciw boardowi**.