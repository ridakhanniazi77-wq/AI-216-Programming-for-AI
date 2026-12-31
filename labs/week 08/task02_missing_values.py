"""Task 2: Missing Values and Defensible Treatment
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main():
    print("=" * 60)
    print("TASK 2: PART A — SMALL TEACHING EXAMPLE")
    print("=" * 60)
    example = pd.DataFrame({
        "room": ["Q101", "Q102", "G201", "C301"],
        "noise_db": [38.0, None, 55.0, 90.0],
        "occupied_seats": [8, 10, None, 15],
    })
    print("1. Original (4 rows):\n", example)

    dropped_occ = example.dropna(subset=["occupied_seats"])
    print(f"\n2. Drop rows missing occupied_seats ({len(dropped_occ)} rows):\n", dropped_occ)

    filled_noise = example.copy()
    filled_noise["noise_was_missing"] = filled_noise["noise_db"].isna()
    median_noise = filled_noise["noise_db"].median()
    filled_noise["noise_db"] = filled_noise["noise_db"].fillna(median_noise)
    print(f"\n3 & 4. Median-imputed noise_db (median={median_noise}) with flag:\n", filled_noise)

    print("\n" + "=" * 60)
    print("TASK 2: PART B — RAW DATASET MISSINGNESS")
    print("=" * 60)
    df = pd.read_csv(DATA_PATH)
    for col in ["occupied_seats", "noise_db", "temperature_c"]:
        print(f"  {col}: {int(df[col].isna().sum())} missing")


if __name__ == "__main__":
    main()
