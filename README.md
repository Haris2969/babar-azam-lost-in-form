# LOST IN FORM — Babar Azam Performance Analysis (Since 2023)

An interactive Power BI dashboard that analyses Babar Azam's form decline since 2023 across Test, ODI (One Day International) and T20I (Twenty20 International) cricket, acting as a cricket analyst: where he is lacking, what caused the loss of form, and where he can improve. Every claim is tied to verified data checked 30 Dec 2026.

![Overview](Screenshots/1.OVERVIEW.svg)

**▶ Live dashboard:** https://haris2969.github.io/haris-ali-paracha-portfolio/babar-azam-lost-in-form.html

## Project Objective

The objective of this project is to diagnose, with data, why Babar Azam has been out of form since 2023 — separating survival, tempo, strike rotation, dismissal patterns and conversion — and to give clear, measurable improvement targets.

## Dashboard Preview

| Overview | Problem Areas |
|---|---|
| ![Overview](Screenshots/1.OVERVIEW.svg) | ![Problem Areas](powerbi-pack/preview/page4-problem-areas.png) |

Power BI report page previews (design previews rendered from the Power BI pack, not Power BI Desktop screenshots) are in `powerbi-pack/preview/`.

## Project Overview

Career: **16,203 international runs, 32 hundreds** (28 before 2023 → 4 since). The dashboard compares **before 2023 vs 2023–2026** with 39 charts, working format/era slicers, exact-value tooltips, a rolling-form drill, a 14-metric era scorecard and a data-quality panel.

| Dashboard Page | Description |
|---|---|
| **Overview** | Era KPIs, before/after split, format slicers |
| **Analysis** | Yearly trends, dismissal mix, rotation, conversion, survival |
| **Insights** | Analyst diagnosis in English, problem areas, improvement plan |
| **Problem Areas** | Evidence, severity and fix for each issue |

## Business Questions

1. Where exactly is Babar Azam lacking since 2023, format by format?
2. Is the problem tempo, survival, strike rotation or conversion?
3. Which dismissal types have increased, and what do they expose?
4. Is he weak against spin, as commonly claimed?
5. What numeric targets would show the form is back?

## Key Performance Indicators (KPIs)

| KPI | Before 2023 | 2023–2026 | Change |
|---|---:|---:|---:|
| Test average | 49.26 | 30.45 | −38.2% |
| ODI average | 59.79 | 40.78 | −31.8% |
| T20I average | 41.42 | 33.54 | −19.0% |
| Test strike rate | 54.94 | 58.17 | +5.9% |
| ODI dot-ball % | 46.6% | 55.1% | +8.5 pp |
| Conversion (100s ÷ 50+ scores) | 26.4% | 10.5% | −15.9 pp |
| Test hundreds since Dec 2022 | — | 0 (9 fifties) | — |

## Key Findings

### 1. Tests — Survival Broke, Tempo Rose
Average fell 49.26 → 30.45 while strike rate rose 54.94 → 58.17. He has not become slower — he is getting out earlier. Innings die at balls 51–100.

### 2. ODIs — Strike Rotation Collapsed
Dot balls 46.6% → 55.1%, singles 37.4% → 30.2%, non-boundary strike rate 57.2 → 46.7, while boundary frequency stayed flat. Spin stops him (strike rate 68.45 against it); it does not dismiss him.

### 3. Stumps Exposed in Every Format
Bowled + LBW (leg before wicket) dismissals rose everywhere: Tests 32.4% → 37.5%, T20Is 20.3% → 32.4%; ODI bowled alone 15.8% → 25.5%.

### 4. Conversion Died
Overall conversion 26.4% → 10.5%; no Test hundred since December 2022 despite nine fifties.

### 5. "Weak Against Spin" Is False
Career Test average against spin is 54.17 vs 38.61 against pace. Pace dismisses him early (29.71 against pace since 2024).

## Business Recommendations

- Protect the stumps early against pace; target Test bowled+LBW under 30%.
- Rotate strike first in ODIs: dot balls under 48%, non-boundary strike rate 55+.
- Reset routine at fifty; conversion back to 25%+.
- Low-risk first 10 balls in T20Is; ducks under 5%.

## Known Issues and Next Steps

| # | Issue | Evidence | Suggested Improvement |
|---|---|---|---|
| 1 | No swing/footwork tracking in public data | Inswing/outswing/footwork percentages are not claimed | Add ball-tracking data if it becomes available |
| 2 | Cricsheet excludes Afghanistan matches | ODI ball-by-ball covers 95.6% of runs | Era averages use official aggregates |
| 3 | Small-sample years spike | T20I 2016, ODI 2020 | Era calculations are the verdict |

## Tools & Technologies

- **Microsoft Power BI Desktop:** Dashboard development and interactive visualisations (PBIP project, 7 pages, 61 DAX measures).
- **DAX:** Era averages, strike rates, conversion, survival and rolling-form measures.
- **Power Query and Data Model:** Star schema in `powerbi-pack/star-schema.md`.
- **Excel:** Workbook with 10 sheets, 19 native charts and live formulas.
- **Git and GitHub:** Version control, project management, and documentation.

## Repository Structure

```text
babar-azam-lost-in-form/
│
├── README.md
├── index.html (live dashboard)
│
├── PowerBI/
│   └── README.md (how to open the PBIP project / zip)
├── powerbi-pbip/ (Power BI project — open in Power BI Desktop)
├── powerbi-pack/ (theme, DAX, Power Query steps, page previews)
│
├── Documentation/
│   └── Case-Study.md
├── Screenshots/
│   └── 1.OVERVIEW.svg
└── live-dashboard/
    └── index.html
```

## How to Use

1. Open the live dashboard link above, or download `BabarAzamLostInForm-PBIP.zip` from this repository.
2. Install and open [Microsoft Power BI Desktop](https://www.microsoft.com/en-us/power-platform/products/power-bi/desktop).
3. Unzip and open the `.pbip` project file, then Refresh. Save As → `.pbix` if you need a PBIX.
4. Use the format/era slicers and hover tooltips to explore.
5. Excel alternative: open `babar-azam-summary.xlsx` — the first sheet links to the live dashboard.

## Project Documentation

- [Case Study](Documentation/Case-Study.md)
- [Power BI Guide](PowerBI/README.md)
- [Cleaning Log](cleaning-log.md)

*Portfolio project using public data — not a paid client engagement. Publisher: Haris Ali Paracha.*

---

**Project:** LOST IN FORM — Babar Azam Performance Analysis  
**Tool:** Microsoft Power BI  
**Author:** Haris Ali Paracha  
**GitHub:** [Haris2969](https://github.com/Haris2969)
