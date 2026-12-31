"""Task 1: Initial Data Quality Audit
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main():
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    print("=" * 60)
    print("TASK 1: INITIAL DATA QUALITY AUDIT")
    print("=" * 60)
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print("\nColumns & dtypes:")
    print(df.dtypes)

    print("\nFirst 3 rows:")
    print(df.head(3).to_string(index=False))
    print("\nLast 3 rows:")
    print(df.tail(3).to_string(index=False))

    missing_count = df.isna().sum()
    missing_pct = (missing_count / len(df) * 100).round(2)
    print("\nMissing values (count & %):")
    print(pd.DataFrame({"missing_count": missing_count, "missing_pct": missing_pct}))

    print("\nUnique space_id values:", sorted(df["space_id"].dropna().unique().tolist()))
    print("\nRaw space_type frequencies:")
    print(df["space_type"].value_counts(dropna=False))

    print("\nDuplicate & missing summary:")
    print("  Exact duplicate rows:", int(df.duplicated().sum()))
    print("  Repeated observation_id rows:", int(df.duplicated(subset=["observation_id"]).sum()))
    print("  Missing required occupied_seats:", int(df["occupied_seats"].isna().sum()))
    print("  Missing optional noise_db:", int(df["noise_db"].isna().sum()))
    print("  Missing optional temperature_c:", int(df["temperature_c"].isna().sum()))


if __name__ == "__main__":
    main()
