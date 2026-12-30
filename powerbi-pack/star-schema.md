# Power BI star schema
FactBattingYear (year, format_key, matches, innings, not_outs, runs, balls, centuries, fifties)
DimFormat (format_key, format) · DimEra (era: Before 2023 / 2023-2026) · DimYear (year)
Relationships: Fact→DimFormat, Fact→DimYear (single direction). Era as calculated column on DimYear.
Import: babar-azam-verified-aggregates.csv. No PBIX included — Power BI Desktop not available in build environment; this pack rebuilds in ~10 minutes.
