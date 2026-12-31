"""Task 7: Encoding, Scaling, and Reproducibility
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

from task04_validation import validate_unique_rows

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def min_max_scale(series: pd.Series) -> pd.Series:
    rng = series.max() - series.min()
    if pd.isna(rng) or rng == 0:
        return pd.Series(0.0, index=series.index)
    return (series - series.min()) / rng


def z_score_scale(series: pd.Series) -> pd.Series:
    std = series.std()
    if pd.isna(std) or std == 0:
        return pd.Series(0.0, index=series.index)
    return (series - series.mean()) / std


def main():
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    df["source_row"] = df.index + 1
    data_cols = [c for c in df.columns if c != "source_row"]
    dedup = df.drop_duplicates(subset=data_cols, keep="first").drop_duplicates(subset=["observation_id"], keep="first")
    valid_df, _ = validate_unique_rows(dedup)

    # Part A: One-hot encoding
    encoded = pd.concat([valid_df, pd.get_dummies(valid_df["space_type"], prefix="type", dtype=int)], axis=1)

    # Part B: Missingness flags & median-imputed derived table
    derived = encoded.copy()
    derived["noise_was_missing"] = derived["noise_db"].isna()
    derived["temperature_was_missing"] = derived["temperature_c"].isna()
    derived["noise_db_filled"] = derived["noise_db"].fillna(derived["noise_db"].median())
    derived["temperature_c_filled"] = derived["temperature_c"].fillna(derived["temperature_c"].median())

    # Part C: Scaling (on filled noise_db)
    derived["noise_minmax"] = min_max_scale(derived["noise_db_filled"])
    derived["noise_zscore"] = z_score_scale(derived["noise_db_filled"])

    print("=" * 60)
    print("TASK 7: ENCODING, MISSINGNESS FLAGS & SCALING")
    print("=" * 60)
    print("One-hot columns added:", [c for c in encoded.columns if c.startswith("type_")])
    print("Row count preserved:", len(derived) == len(valid_df))
    print(derived[["observation_id", "space_type", "noise_db", "noise_was_missing", "noise_minmax", "noise_zscore"]].head(6).round(3).to_string(index=False))


if __name__ == "__main__":
    main()
