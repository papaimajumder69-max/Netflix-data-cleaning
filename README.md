# Netflix Movies and TV Shows — Data Cleaning

## Dataset
- Source: Kaggle (`netflix_titles.csv`, saved as `raw_data.csv`)
- Rows: **8,807** before cleaning -> **8,807** after deduplication (0 exact duplicate rows)

## Changes Made (`clean_data.py`)
1. **Standardized headers**: lowercased, trimmed whitespace, replaced spaces with `_`.
2. **Trimmed text fields**: stripped leading/trailing spaces across string columns.
3. **Fixed column-shift anomaly**: detected **3** duration values (`74 min`, `84 min`, `66 min`) misplaced in `rating`, moved them into missing `duration` cells, and set those `rating` values to null.
4. **Handled missing values**:
   - Filled `director` (2,634), `cast` (825), and `country` (831) with `"Unknown"` to avoid dropping titles needed for catalog analysis.
   - Left `date_added` (10) and `rating` (7 after fixing the 3 shifted rows) as null rather than inventing dates or age ratings.
5. **Formatted dates & types**: converted `date_added` to `dd-mm-yyyy` and enforced nullable integer (`Int64`) on `release_year`.

## Files
- `raw_data.csv` — original dataset
- `cleaned_data.csv` — cleaned dataset
- `clean_data.py` — reproducible Pandas script
