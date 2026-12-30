# Babar Azam — Lost in Form — Power BI Project (PBIP)

## How to open (Windows, Power BI Desktop)
1. Unzip `BabarAzamLostInForm-PBIP.zip` anywhere (keep the folder structure; short path is best, e.g. `C:\HConsultation\`).
2. Double-click **`BabarAzamLostInForm.pbip`** — Power BI Desktop opens the report + semantic model together.
   (If double-click does not work: Desktop → File → Open → select the `.pbip` file.
   Recent Desktop versions open PBIP directly; on older builds enable
   File → Options and settings → Options → Preview features → *Power BI Project (.pbip) save option* and the PBIR/TMDL options, then reopen.)
3. Click **Home → Refresh** once. The data is **embedded** in the model (M `#table` partitions),
   so there is no CSV path to fix and no credentials are needed.
4. Check the sanity numbers below, tweak anything you like, then
   **File → Save as → Power BI file (.pbix)** to get your real `.pbix` with data.
   Keep the PBIP folder too — it is the source-control-friendly version of the same report.

## Honest labels
- This is a genuine Power BI Project (PBIP: TMDL semantic model + PBIR report + custom theme),
  generated as text files and validated with Microsoft's `powerbi-report-author` CLI (`@microsoft/powerbi-report-authoring-cli`, `powerbi-report-author validate BabarAzamLostInForm.Report`): **succeeded, 0 errors, 0 warnings** (30 Dec 2026).
  It has **not** been opened in Power BI Desktop in the build environment (Linux, no Desktop),
  so first open on your machine is the final check.
- The PNGs in `preview/` are the existing **design previews** for these pages — they match the
  PBIP pages but are **not Power BI Desktop screenshots**.
- Publisher: Haris Ali Paracha · H. Consultation. Nothing here is published live.

## Refreshing with newer data later
The embedded snapshot is dated below. To repoint a table at a CSV instead:
Transform data → select the table → Advanced Editor → replace the partition query with
`Csv.Document(File.Contents("C:\path\to\file.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv])`
plus Promote Headers + type steps (see the build pack's power-query steps), keeping column names identical.

## Model
FactBattingYear (34 rows, embedded from `../babar-azam-verified-aggregates.csv`, checked 30 Dec 2026) ·
DimFormat · DimYear (with era) · Splits (published pace/spin figures) · EraMetrics (114 rows: format × era × metric — dot/rotation/dismissal/conversion/median/rolling-10/coverage, ball-by-ball verified) · **61 DAX measures** (42 in _Measures + 19 EraMetrics measures, incl. Balls per Dismissal survival + change %, Runs per Innings change %, Fifty-Plus change pp).
Relationships: DimFormat→Fact, DimYear→Fact (single direction). Theme: stadium green/gold, embedded.
Pages: Overview · Analysis · Insights · Problem Areas · Era Calculations · Dismissals & Rotation · Rolling Form & Quality (1280×720; 35 chart visuals, 12 cards, 2 slicers, 74 visuals total). % change = (2023–2026 − before 2023) ÷ before 2023.

Sanity check (no slicer selection): Total Runs **16,203** · Centuries **32** (28 before 2023 → 4 since).
Raw ball-by-ball deliveries (20k) are not embedded; their verified era aggregates are embedded as EraMetrics and drive the dismissal/rotation charts.
