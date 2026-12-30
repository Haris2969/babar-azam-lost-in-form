# Power Query steps
1. Get Data → Text/CSV → babar-azam-verified-aggregates.csv; promote headers.
2. Set types: year/matches/innings/not_outs/runs/balls/centuries/fifties = Whole Number; average/strike_rate = Decimal.
3. Add Era column: if [year] < 2023 then "Before 2023" else "2023-2026".
4. Keep source + checked columns for audit; load FactBattingYear; build DimFormat/DimYear via Enter Data / duplicate+remove duplicates.
5. Add DAX measures from dax-measures.dax; slicers: Format, Era, Year.
