# Lab 06 — Pandas & Data Manipulation for AI

**Student Name:** Rida Khan  
**Roll Number:** 10603  
**Semester:** 3rd Semester (Fall 2026)  
**Course:** AI-216 — Programming for Artificial Intelligence

---

## Environment
- **Python version:** 3.x
- **Pandas version:** Standard modern release (imported as `import pandas as pd`)
- **How to run the scripts:**
  From the repository root:
  ```bash
  python labs/week06/task01_series_dataframes.py
  python labs/week06/task02_read_inspect.py
  python labs/week06/task03_select_index.py
  python labs/week06/task04_filter.py
  python labs/week06/task05_transform.py
  python labs/week06/task06_data_quality.py
  python labs/week06/task07_grouped_summary.py
  python labs/week06/task08_penguin_pipeline/main.py
  ```

## Dataset
- **Source and license:** Palmer Penguins sample dataset (Horst, Hill, and Gorman, 2020), distributed under CC0.
- **Number of rows and columns:** 344 rows × 8 columns.
- **What one observation represents:** One individual penguin measured near Palmer Station, Antarctica, including its species, island, physical measurements, sex, and observation year.

## Concepts Practiced
- Series and DataFrames
- Reading CSV and JSON records
- Data inspection (`head`, `tail`, `info`, `describe`, `dtypes`)
- Selection with brackets, `.loc`, and `.iloc`
- Boolean filtering with `&`, `|`, `.isin()`, and safe copying (`.copy()`)
- Vectorized transformations, `.assign()`, string normalization, and `pd.to_numeric(..., errors="coerce")`
- Missing values, exact duplicates, and invalid measurement checks
- Aggregation and grouped summaries with `value_counts()`, `groupby()`, and named `agg()`
- Modular, reproducible data pipeline design

## Tasks Completed
1. **Task 1 (`task01_series_dataframes.py`)**: Created and inspected Pandas `Series` and `DataFrame` objects.
2. **Task 2 (`task02_read_inspect.py`)**: Loaded and inspected `data/penguins.csv` and a small JSON records sample.
3. **Task 3 (`task03_select_index.py`)**: Selected columns, demonstrated `.iloc` vs `.loc`, inspected filtered index labels, and reset the index.
4. **Task 4 (`task04_filter.py`)**: Applied single and compound Boolean filters and verified safe mutation using `.copy()`.
5. **Task 5 (`task05_transform.py`)**: Standardized messy text, converted numeric strings safely, and engineered `body_mass_kg`, `flipper_length_cm`, and `bill_ratio`.
6. **Task 6 (`task06_data_quality.py`)**: Audited missing values, exact duplicates, invalid measurements, and categories on both raw data and an intentionally corrupted test copy.
7. **Task 7 (`task07_grouped_summary.py`)**: Computed overall statistics, frequency tables, and grouped summaries by species, island, and species × island.
8. **Task 8 (`task08_penguin_pipeline/`)**: Built a modular pipeline (`quality.py`, `transform.py`, `main.py`) that audits raw data, builds a clean feature table, summarizes by species, and exports verified CSV files.

## Data Quality Findings (Raw Dataset: 344 rows × 8 columns)
- **Missing counts:**
  - `species`: 0
  - `island`: 0
  - `bill_length_mm`: 2
  - `bill_depth_mm`: 2
  - `flipper_length_mm`: 2
  - `body_mass_g`: 2
  - `sex`: 11
  - `year`: 0
- **Exact duplicate count:** 0
- **Invalid (nonpositive `<= 0`) non-missing numeric values:** 0 across all four measurement columns.
- **Category checks:**
  - `species`: Adelie, Chinstrap, Gentoo
  - `island`: Biscoe, Dream, Torgersen

## Testing and Verification

| Test | Input or condition | Expected | Actual | Result |
| --- | --- | --- | --- | --- |
| Missing measurement | Raw `penguins.csv` (2 rows missing all 4 measurements) | Audit counts 2 missing per measurement column; pipeline excludes those 2 rows | Audit reported 2 missing per measurement col; prepared table has 342 rows | Passed |
| Invalid measurement | Intentionally corrupted copy with `body_mass_g = -3500` | Validation flags 1 nonpositive measurement | `task06_data_quality.py` reported `body_mass_g: 1` | Passed |
| Unexpected category | Intentionally corrupted copy with `species = "UnknownSpecies"` | Category check reveals `"UnknownSpecies"` | Species list included `"UnknownSpecies"` | Passed |
| Duplicate row | Intentionally corrupted copy with 1 duplicated row | Duplicate count increases from 0 to 1 | Duplicate count reported as `1` | Passed |
| Copy vs mutation | Added `heavy_penguin` to `biscoe_copy` in Task 4 | Original `penguins` DataFrame unchanged | `"heavy_penguin" in penguins.columns` evaluated to `False` | Passed |
| Export verification | Reload `outputs/penguins_features.csv` and `outputs/species_summary.csv` | Shapes `(342, 10)` and `(3, 4)` with expected columns | Reloaded shapes `(342, 10)` and `(3, 4)` with all expected columns | Passed |

## Pipeline Design
- **`quality.py`:** Pure inspection functions (`summarize_missing_values`, `count_exact_duplicates`, `count_invalid_measurements`) that never mutate input DataFrames.
- **`transform.py`:** `prepare_feature_table(df)` retains only rows with non-missing, positive values in all four required numerical measurements (preserving missing `sex`) and adds `body_mass_kg` and `bill_ratio`. `summarize_by_species(df)` computes grouped counts and means.
- **`main.py`:** Orchestrates loading from `data/penguins.csv`, auditing, transforming, summarizing, exporting to `outputs/`, and re-reading CSVs to verify integrity.
- **Raw vs prepared record counts:** 344 raw rows → 342 prepared rows.
- **Output files:**
  - `labs/week06/outputs/penguins_features.csv` (342 × 10)
  - `labs/week06/outputs/species_summary.csv` (3 × 4)

## Key Findings
- **Grouped statistics:** Gentoo penguins are noticeably heavier and have longer flippers on average (`5.08 kg`, `217.19 mm`) than Chinstrap (`3.73 kg`, `195.82 mm`) and Adelie (`3.70 kg`, `189.95 mm`).
- **Limitation / caution:** Because 9 rows in the prepared feature table still have missing `sex` values, any downstream code using `sex` must explicitly handle missing values rather than assuming the entire table is complete.

## Answers to Key Conceptual Questions
- **`.loc` vs `.iloc`:** `.loc` selects by index labels and column names; `.iloc` selects by integer positions. After filtering, original index labels are preserved, so label `0` may not exist or match position `0`.
- **`&` / `|` vs `and` / `or`:** Pandas requires bitwise operators `&` and `|` with parentheses for element-wise Boolean Series comparisons.
- **`.size()` vs `.count()`:** `.size()` counts all rows in a group (including `NaN`), while `.count()` counts only non-missing values in a specific column.
- **Preserving missing `sex`:** Since `sex` is not one of the four required numerical measurements, dropping rows with missing `sex` would unnecessarily discard valid numerical observations.

## AI Engineering Relevance
Before training any ML model, AI engineers must verify data integrity, separate raw sources from transformed feature tables, handle missing values intentionally, and build modular, reproducible pipelines.
