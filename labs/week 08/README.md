# Lab 08 — Data Preprocessing & Exploratory Data Analysis (EDA)

**Student Name:** Rida Khan  
**Roll Number:** 10603  
**Semester:** 3rd Semester (Fall 2026)  
**Course:** AI-216 — Programming for Artificial Intelligence

---

## Environment
- **Python version:** 3.x
- **Libraries:** `pandas`, `numpy`, `matplotlib` (plus standard library `pathlib`, `json`)
- **How to run:**
  ```bash
  python labs/week08/task01_audit.py
  python labs/week08/task02_missing_values.py
  python labs/week08/task03_duplicates.py
  python labs/week08/task04_validation.py
  python labs/week08/task05_statistics.py
  python labs/week08/task06_visualization.py
  python labs/week08/task07_features.py
  python labs/week08/task08_eda_pipeline/main.py
  ```

## Dataset & Provenance
- **Source:** `data/study_space_observations.csv` (46 synthetic teaching observations × 9 columns).
- Preserved unchanged; all processed tables, reports, and plots are written to `labs/week08/outputs/`.

## Pipeline Sanity Checks (Task 8)

| Check | Expected | Actual |
| --- | :---: | :---: |
| Source rows | 46 | 46 |
| Source columns | 9 | 9 |
| Exact duplicate rows excluded | 1 | 1 |
| Conflicting-ID rows excluded | 1 | 1 |
| Invalid distinct observations excluded | 8 | 8 |
| Valid unique observations | 36 | 36 |
| Missing `noise_db` among valid rows (before fill) | 4 | 4 |
| Missing `temperature_c` among valid rows (before fill) | 3 | 3 |
| Canonical space types represented | 3 | 3 |

`36 + 8 + 1 + 1 = 46` reconciles all source rows. `OBS-022` (94 dB) and `OBS-027` (37 °C) are preserved as unusual-but-valid readings.

## Grouped Summary by Canonical `space_type`

| space_type | observations | mean_occupancy_ratio | median_occupancy_ratio | median_noise_db | mean_temperature_c |
| --- | :---: | :---: | :---: | :---: | :---: |
| computer | 12 | 0.502 | 0.492 | 48.50 | 24.955 |
| group | 12 | 0.521 | 0.528 | 59.45 | 22.617 |
| quiet | 12 | 0.556 | 0.612 | 38.35 | 22.630 |

## Visualizations & Interpretations
1. **Occupancy Ratio Histogram (`outputs/plots/occupancy_ratio_histogram.png`):** Shows the distribution of all 36 valid observations across `[0, 1]`. Most observations sit in the moderate range (`0.4–0.7`), with boundary readings at `0.0` and `1.0`. It does not show time-of-day or individual room identity.
2. **Noise by Space Type Boxplot (`outputs/plots/noise_by_space_type_boxplot.png`):** Compares observed (non-missing) `noise_db` values across `quiet`, `group`, and `computer`. `group` spaces have the highest median noise (`59.45 dB`) and display the valid high reading `OBS-022` (`94 dB`) as an upper outlier.
3. **Temperature vs. Occupancy Scatter (`outputs/plots/temperature_vs_occupancy_scatter.png`):** Plots pairs where `temperature_c` is observed (33 points across the 3 space types). No strong linear trend is visible, and the high valid reading `OBS-027` (`37 °C`) stands out clearly. Association does not establish causation.

## Output Files
- `outputs/valid_observations.csv`
- `outputs/excluded_rows.csv`
- `outputs/summary_by_space_type.csv`
- `outputs/quality_report.json`
- `outputs/plots/occupancy_ratio_histogram.png`
- `outputs/plots/noise_by_space_type_boxplot.png`
- `outputs/plots/temperature_vs_occupancy_scatter.png`
