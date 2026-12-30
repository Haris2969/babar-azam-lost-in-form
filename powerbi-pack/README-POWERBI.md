# Recruiter upgrade (30 Dec 2026) — read first
39-chart interactive HTML dashboard (format/era slicers, tooltips, rolling-form drill); this pack has **7 preview pages** (`preview/page1`–`page7`, design previews not Desktop screenshots) and the PBIP carries **61 DAX measures** (42 _Measures + 19 EraMetrics; EraMetrics 114 rows incl. median, rolling-10 era-end, coverage). PBIP validated: `powerbi-report-author validate` succeeded, 0 errors, 0 warnings. % change = (2023–2026 − before 2023) ÷ before 2023 × 100. Open `../powerbi-pbip/` first; steps below remain valid for a manual rebuild.

---
# Build this report in Power BI Desktop — Babar Azam "LOST IN FORM"

Design preview (not Desktop screenshots): `preview/page1-overview.png`,
`preview/page2-analysis.png`, `preview/page3-insights.png`,
`preview/model-diagram.png`. No PBIX is included — Power BI Desktop was not
available in the build environment. This pack rebuilds the report in ~10–15
minutes. All numbers come from `../babar-azam-verified-aggregates.csv`
(checked 30 Dec 2026); the pace/spin splits on page 3 come from
`../README-case-study.md` (career Test: 54.17 vs spin, 38.61 vs pace,
29.71 vs pace since 2024; ODI SR 68.45 vs spin; bowled+LBW 32%).

## 1. Import the data
1. Open Power BI Desktop → **Get data → Text/CSV** → select
   `babar-azam-verified-aggregates.csv` (one folder up from this pack).
2. **Transform Data** to open Power Query, then follow `power-query-steps.md`:
   promote headers; set `year, matches, innings, not_outs, runs, balls,
   centuries, fifties` to Whole Number and `average, strike_rate` to Decimal.
3. Rename the query to **FactBattingYear**. Keep `source` and `checked`
   columns for audit; hide them from report view later if you like.
4. **Close & Apply.**

## 2. Build the dimension tables
- **DimYear**: Home → Enter data → one column `year` with 2015–2026.
  Then Modelling → New column:
  `era = IF(DimYear[year] < 2023, "Before 2023", "2023-2026")`
- **DimFormat**: Enter data → `format_key` 1/2/3 and `format`
  Test/ODI/T20I. Add a matching `format_key` column to FactBattingYear in
  Power Query (conditional column on `format`), or relate on `format` text
  directly — either works; the preview model uses `format_key`.
- Optional: **_Measures** table (Enter data, one dummy row, delete the
  column) to hold all measures in one place.

## 3. Relationships (Model view)
- `DimFormat[format_key]` **1 → \*** `FactBattingYear[format_key]`
- `DimYear[year]` **1 → \*** `FactBattingYear[year]`
- Both single-direction (dimension filters fact). See
  `preview/model-diagram.png`. Do not create a separate DimEra table —
  Era lives as the calculated column on DimYear.

## 4. Paste the DAX measures (18)
Open `dax-measures.dax`. For each line: select the `_Measures` table →
**Modelling → New measure** → paste the line → Enter. There are exactly
**18 measures**: Total Runs, Dismissals, Batting Average, Strike Rate,
Centuries, Fifties, Runs Since 2023, Avg Before 2023, Avg Since 2023,
Avg Drop, Conversion %, Conversion Before 2023, Conversion Since 2023,
SR Before 2023, SR Since 2023, Avg Drop %, Centuries Before 2023,
Centuries Since 2023.
Format: Batting Average / Strike Rate / Avg Drop → 2 decimals;
Conversion % measures and Avg Drop % → percentage, 1 decimal.
Sanity check with no filters: Total Runs = **16,203**, Centuries = **32**,
Centuries Before 2023 = **28**, Centuries Since 2023 = **4**.

## 5. Import the theme
**View → Themes → Browse for themes** → select `babar-theme.json` in this
folder. This applies the dark stadium green/gold palette, card/table/slicer
styling and Segoe UI text classes. Set each page's canvas background to
`#0A1F14` (Format pane → Canvas background) if it does not pick it up.

## 6. Page 1 — Overview (1280×720, 16:9)
- Title textbox: "LOST IN FORM — Babar Azam since 2023" + subtitle with
  publisher credit "Publisher: Haris Ali Paracha · H. Consultation".
- **Slicers** (top): `DimFormat[format]` and `DimYear[era]`, tile/button
  style, single-select off, "Select all" on.
- **4 KPI cards**: Total Runs (16,203), Centuries (32; detail label
  28 before → 4 since), Conversion Before/Since (26.4% → 10.5%),
  Avg Before/Since filtered to Test (49.26 → 30.45).
- **Clustered column chart**: axis `DimFormat[format]`, values
  Avg Before 2023 + Avg Since 2023, data labels on.
- **Table**: rows `DimFormat[format]`; values Runs (before/since via
  CALCULATE or era split), Avg Before/Since, SR Before/Since,
  Centuries Before/Since.
- Headline textbox: "In Tests Babar didn't slow down — he stopped
  surviving. In ODIs both average and tempo broke."

## 7. Page 2 — Analysis
- **Line chart**: axis `DimYear[year]`, values Batting Average, legend
  `DimFormat[format]`. Note the early small-sample spikes (T20I 2016
  116.00, ODI 2020 110.50) in a textbox so nobody misreads them.
- **Clustered bar chart**: Conversion Before 2023 vs Conversion Since 2023
  by format (Test 25.7%→0%, ODI 43.6%→15.8%, T20I 6.2%→10.0%).
- **Cards/textboxes — centuries drought**: 0 Test hundreds since Dec 2022
  (last 161 vs NZ, Karachi; 9 fifties, 0 conversions); ODI 807-day drought
  ended 14 Nov 2025; 28 hundreds before 2023 → 4 since.

## 8. Page 3 — Insights
- **Bar chart (Enter-data table `Splits`)**: Test vs spin 54.17, Test vs
  pace 38.61, Test vs pace since 2024 29.71 — these splits are not in the
  CSV; type them from `../README-case-study.md` and cite it in a footnote.
- Diagnosis textbox (Roman Urdu quote from the case study) + "weak vs spin
  is FALSE; ODI spin SR 68.45; bowled+LBW 32%".
- **Five findings** textbox and **improvement-plan table** (survive pace
  29.71→38.61+, convert fifties, rotate vs ODI spin SR 68.45→80+, rebuild
  ODI tempo 68.84→89.74 zone).

## 9. Finish
- Footer textbox on every page: data checked 30 Dec 2026 + sources
  (ESPNcricinfo / Times of India / CricKrida / CricSearch — full list in
  `../README-case-study.md`) and the aggregates-only limitation.
- File → Save as `Babar-Azam-Lost-In-Form.pbix`. Publish only after
  Haris approves — the preview PNGs are design renders from this pack,
  not Power BI Desktop screenshots.

## v3 update (30 Dec 2026)
Added Page 4 — Problem Areas (preview/page4-problem-areas.png): incoming ball, outswinger (observation only), footwork, spin tempo, rotation collapse, conversion, T20I start. Ball-by-ball CSVs in ../data-ballbyball/ feed FactDeliveries/FactDismissals; 4 new DAX measures appended (Dot Ball %, Bowled LBW %, Non-Boundary SR, Duck %).
