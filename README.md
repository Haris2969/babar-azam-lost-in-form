# LOST IN FORM — Babar Azam, chart-first (since 2023)

**Publisher: Haris Ali Paracha · H. Consultation** — Power BI portfolio case study. Data checked **30 Dec 2026**. **Preview only — not published.** Chart-first, recruiter upgrade: 39 charts, working format/era slicers, hover tooltips with exact values, rolling-form drill (metric × 5/10/20-innings window), era scorecard table and data-quality panel; every calculation shown with its formula.

## Diagnosis in one line
Not slower — out earlier. ODI (One Day International) strike rotation collapsed; Test and T20I (Twenty20 International) tempo held. Career: 16,203 runs, 32 hundreds (28 before 2023 → 4 since).

## Calculations (formula → headline result)
| Calculation | Formula | Result (before 2023 → 2023–2026) |
|---|---|---|
| Batting average | runs ÷ (innings − not-outs) | Test 49.26 → 30.45 · ODI 59.79 → 40.78 · T20I 41.42 → 33.54 |
| Strike rate (SR) | 100 × runs ÷ balls | Test 54.94 → 58.17 · ODI 89.74 → 79.57 · T20I 127.81 → 128.60 |
| % change | (2023–2026 − before) ÷ before × 100 | Avg: Test −38.2%, ODI −31.8%, T20I −19.0% · SR: +5.9%, −11.3%, +0.6% |
| Conversion % | 100s ÷ (100s + 50s) × 100 | All 26.4% → 10.5% · ODI 43.6% → 15.8% · Test 25.7% → 0% (0/9) |
| Fifty-plus % | (100s + 50s) ÷ innings × 100 | Test 42.2% → 21.4% · ODI 43.3% → 34.5% · T20I 34.0% → 23.8% |
| Balls / innings | balls ÷ innings | Test 79.9 → 49.9 (−37.6%) · ODI 57.7 → 47.5 · T20I 27.9 → 23.0 |
| Dot % / Rotation % | dots ÷ balls · (1s+2s+3s) ÷ balls | ODI dots 46.6% → 55.1% (+8.5 pp) · rotation 44.3% → 36.0% |
| Non-boundary SR | 100 × non-boundary runs ÷ non-boundary balls | ODI 57.2 → 46.7 (−18.3%) |
| Balls per boundary | balls ÷ (4s + 6s) | ODI 11.0 → 11.2 — flat, **not** the problem |
| Dismissal share | type ÷ all dismissals × 100 | Bowled+LBW: Test 32.4% → 37.5%, ODI 30.3% → 36.2%, T20I 20.3% → 32.4% |
| Duck % / Under-30 % | count ÷ innings × 100 | T20I ducks 4.3% → 11.9% · ODI under-30 34.1% → 52.9% |
| First-10 out % | out ≤10 balls ÷ innings × 100 | T20I 25.0% → 31.0% · Test/ODI starts stable |
| Balls / dismissal (survival) | balls ÷ dismissals | Test 89.7 → 52.4 (−41.6%) · ODI 66.6 → 51.3 (−23.1%) · T20I 32.4 → 26.1 (−19.5%) |
| Rolling-10 average | runs ÷ dismissals, last 10 innings | ODI end-2022 93.0 → latest 42.1 · Test 62.0 → 44.9 · T20I 21.5 → 34.8 |
| Median score | middle innings score | Test 30.0 → 24.0 · ODI 40.5 → 29.0 · T20I 30.5 → 24.5 |

pp = percentage points. Era averages/SR from official yearly aggregates; dot/rotation/dismissal/score figures from Cricsheet ball-by-ball.

## Key Findings
1. **Test — survival broke, tempo rose.** Avg −38.2%, SR +5.9%; innings die at balls 51–100 (31.0% of innings end there, was 12.0%). Fix: wicket preservation.
2. **ODI — rotation collapsed.** Dots +8.5 pp, singles 37.4% → 30.2%, non-boundary SR −18.3%, boundary frequency flat. Fix: singles first.
3. **Stumps exposed, all formats.** Bowled+LBW up everywhere (table above); ODI bowled alone 15.8% → 25.5%, stumpings 0 → 5. Fix: protect middle-and-leg.
4. **Conversion died.** 26.4% → 10.5%; no Test hundred since Dec 2022. Fix: reset routine at 50.
5. **T20I — start risk, tempo intact.** Ducks ×2.7, out ≤10 balls 31.0%, SR flat ~128. Fix: low-risk first 10 balls.

**Not the problem:** boundary frequency, T20I tempo, Test SR, career Test batting vs spin (54.17 vs pace 38.61).

## Targets
Test bowled+LBW under 30% · ODI dots under 48%, non-boundary SR 55+ · conversion 25%+ · T20I ducks under 5%.

## Deliverables
- `babar-azam-form-analysis.html` — 39 SVG charts, 8 KPI cards, sticky format/era slicers (dim/hide + table highlight), exact-value hover/keyboard tooltips, rolling-form toggle (average/SR × 5/10/20 innings), 14-metric era scorecard table with % change, phase-survival + median/IQR charts, data-quality panel, short diagnosis letter. Mobile-verified (no horizontal overflow), contrast ≥5.9:1. Rebuild: `build_dashboard_v4.py`.
- `powerbi-pack/` — theme, DAX (61 measures total in PBIP), 7 preview pages + model diagram.
- `powerbi-pbip/` + `BabarAzamLostInForm-PBIP.zip` — 7 pages, 35 chart visuals, 12 cards, 2 slicers; EraMetrics 114 rows; 61 DAX measures (42 _Measures + 19 EraMetrics). Validated with Microsoft `powerbi-report-author` CLI (`@microsoft/powerbi-report-authoring-cli`): **succeeded, 0 errors, 0 warnings**.
- `babar-azam-summary.xlsx` — 10 sheets, 19 native charts, live % -change formulas (Era_Scorecard), rolling-form data + charts, phase survival, data-quality sheet.
- Screenshots: `babar-azam-dashboard-preview.png` (desktop), `babar-azam-dashboard-preview-mobile.png`.

## Method, sources, limits
Official yearly aggregates (`babar-azam-verified-aggregates.csv`, checked 30 Dec 2026) + Cricsheet ball-by-ball (`data-ballbyball/`, 19,999 deliveries; Test 100% coverage, ODI 95.6% of runs, T20I 98.9% — Afghanistan matches withheld by Cricsheet). No swing/footwork claims (tracking data not shown). Small-sample years spike (T20I 2016, ODI 2020) — era calculations are the verdict. Glossary: SR = strike rate · LBW = leg before wicket · duck = out for 0 · dot ball = no run scored.


## Live dashboard

▶ https://haris2969.github.io/haris-ali-paracha-portfolio/babar-azam-lost-in-form.html

Publisher: Haris Ali Paracha. Portfolio project using public data — not client work.
