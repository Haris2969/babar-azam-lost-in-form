# Babar Azam — ball-by-ball analysis (Cricsheet), Before 2023 vs 2023–2026

Computed 30 Dec 2026 for the "LOST IN FORM" dashboard upgrade. All numbers below are
computed directly from Cricsheet ball-by-ball JSON; nothing is estimated or invented.
Where Cricsheet cannot answer a question, that is stated explicitly.

## Source and methodology

- Downloaded 30 Dec 2026 into `/tmp/babar-cricsheet/` from cricsheet.org:
  - `https://cricsheet.org/downloads/tests_json.zip` (17 MB, 934 Test matches in archive)
  - `https://cricsheet.org/downloads/odis_json.zip` (22 MB, 3,289 ODI matches)
  - `https://cricsheet.org/downloads/t20s_json.zip` (23 MB, 5,954 T20 matches; filtered to men's international)
  - SHA-256: tests `9696da3e754ec567c2c8f8f5c9e1f0bc25419ca5459eeb94d8ffa6466a888bc6`,
    odis `6db7062e7e0349cfeabb4b580a19258e25e92d6cbe41fde0770b061920491961`,
    t20s `572b92af6be14e56a2a620e69854b89286f108050e7b71a3e3d76e01530c8aed`
  - Archive README (all three): matches involving the Afghanistan men's team are withheld
    under Cricsheet policy (16 Tests / 162 ODIs / 166 T20s withheld archive-wide).
- Filter: men's international, Pakistan in teams, "Babar Azam" in Pakistan XI.
- Era split by match start date: **Before 2023** = before 2023-01-01; **2023–2026** = 2023-01-01 onwards.
- Balls faced excludes wides; no-balls count as balls faced. Runs = runs off the bat.
- Dot ball % = balls faced with 0 runs off the bat (a second column in `scoring_profile.csv`
  gives 0 team runs, i.e. excluding byes/leg-byes). Singles/rotation = 1/2/3 runs off the bat.
  Boundary % = runs from 4s+6s as % of total runs (boundary-ball % also in the CSV).
- Super overs excluded (official stats exclude them; Babar did not bat in either super over
  in the data — ODI vs Zimbabwe 2020, T20I vs USA 2024).
- One retired-hurt innings (Test vs England, 24 May 2018, 68* off 120) counts as not out,
  matching official records. Run outs as non-striker count as dismissals at the balls-faced
  count reached at that point.
- Official comparison totals are from `../babar-azam-verified-aggregates.csv` (checked 30 Dec 2026).
- Reproducibility: `compute_step1_extract.py` + `compute_step2_tables.py` in this folder
  (they read the zips from `/tmp/babar-cricsheet/`). Audit files:
  `babar_deliveries_cricsheet.csv` (19,999 deliveries incl. wides),
  `babar_innings_list_cricsheet.csv` (398 innings), `babar_dismissals_list_cricsheet.csv` (354 events incl. 1 retired hurt).

## Coverage vs official totals — read this before using any number

| Format | Era | Cricsheet matches (in XI) / official | Innings / official | Runs / official | Runs coverage | Balls / official |
|---|---|---|---|---|---|---|
| Test | Before 2023 | 46/46 | 83/83 | 3,645/3,645 | **100%** | 6,635/6,635 |
| Test | 2023–2026 | 22/22 | 42/42 | 1,218/1,218 | **100%** | 2,094/2,094 |
| ODI | Before 2023 | 90/92 | 88/90 | 4,553/4,664 | 97.6% | 5,052/5,197 |
| ODI | 2023–2026 | 52/56 | 51/55 | 1,893/2,080 | **91.0%** | 2,367/2,614 |
| T20I | Before 2023 | 97/99 | 92/94 | 3,304/3,355 | 98.5% | 2,577/2,625 |
| T20I | 2023–2026 | 45/46 | 42/42 | 1,241/1,241 | **100% of runs/innings** (1 match where he did not bat is missing) | 965/965 |

- **Test data is complete** — every year reconciles exactly (matches, innings, runs, balls).
  Babar has never played a Test vs Afghanistan, so the withheld-matches policy does not bite.
- **All ODI/T20I gaps are consistent with withheld Afghanistan matches.** Year-by-year
  reconciliation (`yearly_reconciliation.csv`) shows gaps only in: ODI 2018 (1 match,
  66 runs off 94 balls missing), ODI 2019 (1 match, 45 off 51), ODI 2023 (4 matches,
  187 runs off 247 balls), T20I 2021 (1 match, 51 off 46), T20I 2022 (1 match, 0 off 1),
  T20I 2026 (1 match, did not bat). These missing-innings figures are arithmetic differences
  vs the verified aggregates, not Cricsheet records. There are therefore **no vs-Afghanistan
  rows** in `vs_opposition.csv`.
- Bias warning: the missing 2023 ODI innings (187 runs, 4 dismissals = avg 46.75) were
  better than his Cricsheet 2023–2026 ODI average (40.28; official era average 40.78), so
  Cricsheet-only ODI 2023–2026 splits slightly *understate* him. Direction of every big
  ODI finding below is far larger than this bias, but quote era averages from the official
  aggregates, not from Cricsheet, on the dashboard.
- One 1-ball discrepancy: T20I 2019 Cricsheet balls 273 vs official 274 (runs and innings
  exact). Immaterial; noted for honesty.

## Dismissal types (% of dismissals) — `dismissal_types.csv`

| Format | Era | Dismissals | Caught (incl. c&b) | Bowled | LBW | Bowled+LBW | Stumped | Run out |
|---|---|---|---|---|---|---|---|---|
| Test | Before 2023 | 74 | 44 (59.5%) | 11 (14.9%) | 13 (17.6%) | 24 (32.4%) | 1 (1.4%) | 5 (6.8%) |
| Test | 2023–2026 | 40 | 23 (57.5%) | 6 (15.0%) | 9 (22.5%) | 15 (37.5%) | 0 | 2 (5.0%) |
| ODI | Before 2023 | 76 | 50 (65.8%) | 12 (15.8%) | 11 (14.5%) | 23 (30.3%) | 0 (0%) | 3 (3.9%) |
| ODI | 2023–2026 | 47 | 24 (51.1%) | 12 (25.5%) | 5 (10.6%) | 17 (36.2%) | **5 (10.6%)** | 1 (2.1%) |
| T20I | Before 2023 | 79 | 55 (69.6%) | 11 (13.9%) | 5 (6.3%) | 16 (20.3%) | 2 (2.5%) | 6 (7.6%) |
| T20I | 2023–2026 | 37 | 24 (64.9%) | 6 (16.2%) | 6 (16.2%) | 12 (32.4%) | 1 (2.7%) | 0 |

Headlines: ODI bowled share nearly doubled (15.8% → 25.5%) and he was stumped 5 times
after 2023 vs never before in ODIs; T20I bowled+LBW jumped 20.3% → 32.4%; Test LBW
17.6% → 22.5% while caught share was flat.

**Caught by wicketkeeper: cannot be computed from Cricsheet.** The JSON records the
fielder's name for caught/stumped/run-out dismissals (see `babar_dismissals_list_cricsheet.csv`)
but does not flag who the wicketkeeper was. Identifying keepers would require an external
per-match keeper list, so it is not reported rather than guessed.
**Bowler type (pace/spin): not in Cricsheet — not computed, do not claim a spin weakness from this data.**

## Scoring profile — `scoring_profile.csv`

| Format | Era | Balls | SR | Dot % | Singles % of balls | Rotation (1–3) % | 4s/6s | Boundary runs % | Non-boundary SR | Balls/boundary |
|---|---|---|---|---|---|---|---|---|---|---|
| Test | Before 2023 | 6,635 | 54.94 | 72.3 | 15.9 | 21.0 | 424/22 | 50.2 | 29.36 | 14.88 |
| Test | 2023–2026 | 2,094 | 58.17 | 71.7 | 16.2 | 20.3 | 161/7 | 56.3 | 27.62 | 12.46 |
| ODI | Before 2023 | 5,052 | 90.12 | 46.6 | 37.4 | 44.3 | 414/45 | 42.3 | 57.20 | 11.01 |
| ODI | 2023–2026 | 2,367 | 79.97 | 55.1 | 30.2 | 36.0 | 190/21 | 46.8 | 46.71 | 11.22 |
| T20I | Before 2023 | 2,577 | 128.21 | 30.9 | 45.4 | 53.5 | 351/50 | 51.6 | 73.53 | 6.43 |
| T20I | 2023–2026 | 965 | 128.60 | 33.9 | 42.1 | 50.4 | 122/30 | 53.8 | 70.48 | 6.35 |

Headlines: the ODI decline is a strike-rotation collapse — dot % 46.6 → 55.1 (+8.5 pts),
singles 37.4% → 30.2% of balls, non-boundary SR 57.2 → 46.7 — while boundary frequency
barely moved (11.0 → 11.2 balls/boundary). In Tests his SR actually rose and dots were
flat; he became more boundary-dependent (50.2% → 56.3% of runs). T20I SR is flat
(128.2 → 128.6) with slightly more dots and fewer singles.

## First 10 balls of innings — `first_10_balls.csv` (+ `balls_faced_bands.csv`)

| Format | Era | Innings | Balls (first 10) | Runs | SR | Dismissals ≤10 balls | % of innings | Dot % |
|---|---|---|---|---|---|---|---|---|
| Test | Before 2023 | 83 | 761 | 314 | 41.26 | 13 | 15.7% | 82.3 |
| Test | 2023–2026 | 42 | 401 | 226 | 56.36 | 6 | 14.3% | 74.6 |
| ODI | Before 2023 | 88 | 835 | 559 | 66.95 | 7 | 8.0% | 64.2 |
| ODI | 2023–2026 | 51 | 486 | 304 | 62.55 | 4 | 7.8% | 69.8 |
| T20I | Before 2023 | 92 | 829 | 940 | 113.39 | 23 | 25.0% | 42.8 |
| T20I | 2023–2026 | 42 | 349 | 373 | 106.88 | 13 | **31.0%** | 47.3 |

Headlines: early dismissal is a T20I problem (25.0% → 31.0% out within 10 balls), not a
Test/ODI one. The deeper bands (`balls_faced_bands.csv`) show where innings now die:
Test balls 51–100 — 10 dismissals in 1,879 balls before 2023 vs 13 in 513 balls after;
Test balls 101+ shrank from 1,823 balls to 108. ODI balls 11–20 dismissals: 10 in 88
innings before vs 10 in 51 after; ODI balls 51–100: 22 dismissals/1,451 balls before vs
17/547 after.

## Match phase — `match_phase.csv`

ODI (by innings over): Powerplay 1–10 SR 74.74 → 69.16, balls/dismissal 86.7 → 55.4
(954 balls/11 out → 775/14). Middle 11–40 SR 89.19 → 81.98, balls/dismissal 77.1 → 50.5.
Death 41–50 SR 135.77 → 149.35 but on only 397 → 77 balls (he rarely lasts that long now —
that shrinkage is itself the story; do not headline the death SR).
T20I: Powerplay 1–6 SR 118.32 → 117.06, balls/dismissal 32.9 → 22.7 (1,086/33 → 340/15).
Middle 7–15 SR 132.20 → 128.23, balls/dismissal 50.8 → 36.6. Death 16–20 SR 153.85 →
182.89 on 221 → 76 balls (small sample).
Test (by balls faced, since he bats #3/#4 — `batting_position.csv`: 64% at #4 in 2023–2026):
balls 1–20 SR 47.83 → 58.08, balls/dismissal 75.2 → 56.2; balls 21–60 SR 58.81 → 55.28,
96.2 → 64.2; balls 61+ SR 55.76 → 63.87, balls/dismissal 93.8 → 35.8 (3,284 balls/35 out
before vs 465/13 after). Innings-over reference in `test_innings_over_phase_reference.csv`
(overs 81+: 1,424 balls before vs 16 after).

## Score distribution (% of innings) — `score_distribution.csv`

| Format | Era | Inns | Duck | 1–9 | <10 | 10–29 | 30–49 | 50–99 | 100+ | 50+ |
|---|---|---|---|---|---|---|---|---|---|---|
| Test | Before 2023 | 83 | 7 (8.4%) | 17 | 28.9% | 17 (20.5%) | 7 (8.4%) | 26 (31.3%) | 9 (10.8%) | 42.2% |
| Test | 2023–2026 | 42 | 1 (2.4%) | 10 | 26.2% | 14 (33.3%) | 8 (19.0%) | 9 (21.4%) | **0** | 21.4% |
| ODI | Before 2023 | 88 | 3 (3.4%) | 8 | 12.5% | 19 (21.6%) | 20 (22.7%) | 21 (23.9%) | 17 (19.3%) | 43.2% |
| ODI | 2023–2026 | 51 | 2 (3.9%) | 7 | 17.6% | 18 (35.3%) | 8 (15.7%) | 13 (25.5%) | 3 (5.9%) | 31.4% |
| T20I | Before 2023 | 92 | 4 (4.3%) | 19 | 25.0% | 22 (23.9%) | 16 (17.4%) | 29 (31.5%) | 2 (2.2%) | 33.7% |
| T20I | 2023–2026 | 42 | 5 (**11.9%**) | 7 | 28.6% | 10 (23.8%) | 10 (23.8%) | 9 (21.4%) | 1 (2.4%) | 23.8% |

(Cricsheet innings only; official 50+ counts incl. Afghanistan innings: ODI 39 before /
19 after, T20I 32 before / 10 after, Test unchanged 35/9.) Conversion of 50+ to 100
(official): Test 9/35 (25.7%) → 0/9; ODI 17/39 (43.6%) → 3/19 (15.8%); T20I 2/32 → 1/10.

## Vs opposition (average, Before 2023 → 2023–2026) — `vs_opposition.csv`

Full table in CSV with innings/runs/balls/SR and a <5-innings small-sample flag.
Notable (innings before/after in brackets):
- Test: AUS 44.39 (19) → 21.00 (6); ENG 61.10 (12) → 22.00 (6); SL 63.56 (11) → 28.00 (6);
  NZ 64.89 (11) → 25.50 (2, small); SA 34.30 (10) → 40.50 (8); WI 38.09 (12) → 39.67 (8).
- ODI: AUS 73.50 (9) → 44.60 (7); SA 65.38 (10) → 33.25 (8); SL 62.00 (9) → 39.71 (8);
  NZ 41.50 (11) → 51.64 (15); ENG 48.00 (19) → 27.33 (3, small); IND 31.60 (5) → 27.67 (3, small).
- T20I: AUS 63.83 (8) → 24.60 (6); NZ 45.78 (11) → 39.00 (13); SA 37.82 (11) → 27.50 (5);
  ENG 49.33 (15) → 31.00 (3, small); IND 30.67 (4) → 9.00 (2, small); SL 16.29 (8) → 26.50 (3, small).
- No Afghanistan rows (withheld, see coverage). No Test vs India in either era.

## What cannot be computed from Cricsheet (do not put on the dashboard)

- Pace vs spin splits, bowler-type weakness (e.g. "weak vs spin") — bowler type is not in the data.
- Caught-by-wicketkeeper counts — fielder names exist, keeper identity does not.
- Shot selection, false-shot %, wagon wheel, ball speed/length/line — not in Cricsheet JSON.
- Anything about the 6 missing ODI / 2 missing T20I innings beyond the aggregate
  differences noted above.

## Dashboard-ready story (all figures above)

1. **ODI = rotation collapse, not boundary loss.** Dot % +8.5 pts, singles −7.2 pts,
   non-boundary SR 57.2 → 46.7, balls/boundary unchanged; bowled share 15.8% → 25.5%,
   5 stumpings after 2023 vs 0 before; powerplay balls/dismissal 86.7 → 55.4.
2. **Test = conversion/long-innings collapse, not starts or scoring speed.** SR up
   (54.9 → 58.2), first-10 dismissals flat, but 50+ rate 42.2% → 21.4%, zero hundreds,
   balls 101+ collapsed 1,823 → 108, dismissals in balls 51–100 tripled per ball.
3. **T20I = early dismissals at the same scoring speed.** SR flat at ~128, but ducks
   4.3% → 11.9%, out within 10 balls 25.0% → 31.0%, bowled+LBW 20.3% → 32.4%,
   powerplay balls/dismissal 32.9 → 22.7; also batting lower (#3/#4 in 66.7% of innings
   after 2023 vs opening in 77.2% before — see `batting_position.csv`).

## Files in this folder

`coverage_vs_official.csv`, `yearly_reconciliation.csv`, `dismissal_types.csv`,
`scoring_profile.csv`, `first_10_balls.csv`, `balls_faced_bands.csv`, `match_phase.csv`,
`test_innings_over_phase_reference.csv`, `score_distribution.csv`, `vs_opposition.csv`,
`batting_position.csv`, plus audit lists `babar_innings_list_cricsheet.csv`,
`babar_dismissals_list_cricsheet.csv`, `babar_deliveries_cricsheet.csv` and the two
compute scripts. Suggested dashboard footnote: "Ball-by-ball: Cricsheet (downloaded
30 Dec 2026). Test 100% coverage; ODI 95.6% / T20I 98.9% of career runs — Afghanistan
matches withheld by Cricsheet. Era averages from verified official aggregates."
