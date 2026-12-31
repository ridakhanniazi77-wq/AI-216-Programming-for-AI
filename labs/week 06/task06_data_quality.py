"""Task 6: Basic Data-Quality Inspection
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]


def audit_dataframe(df, label="Dataset"):
    print("=" * 60)
    print(f"DATA-QUALITY AUDIT: {label}")
    print("=" * 60)

    print(f"1. Total records: {len(df)}")
    print("\n2. Missing values per column:")
    print(df.isna().sum())

    dup_count = int(df.duplicated().sum())
    print(f"\n3. Exact duplicate rows: {dup_count}")

    missing_sex = int(df["sex"].isna().sum()) if "sex" in df.columns else 0
    print(f"4. Missing 'sex' values: {missing_sex}")

    print("\n5. Nonpositive (<= 0) non-missing measurements:")
    for col in MEASUREMENT_COLUMNS:
        if col in df.columns:
            invalid_count = int((df[col].notna() & (df[col] <= 0)).sum())
            print(f"   - {col}: {invalid_count}")

    print("\n6. Categories:")
    if "species" in df.columns:
        print("   - species:", sorted(df["species"].dropna().unique().tolist()))
    if "island" in df.columns:
        print("   - island:", sorted(df["island"].dropna().unique().tolist()))


def main():
    penguins = pd.read_csv(DATA_PATH)
    audit_dataframe(penguins, label="Original Palmer Penguins CSV")

    print("\n" + "-" * 60)
    print("PART B: Intentionally Corrupted Test Copy Verification")
    print("-" * 60)

    corrupted_sample = penguins.head(5).copy()
    corrupted_sample.loc[corrupted_sample.index[0], "body_mass_g"] = -3500
    corrupted_sample.loc[corrupted_sample.index[1], "species"] = "UnknownSpecies"
    corrupted_sample = pd.concat(
        [corrupted_sample, corrupted_sample.iloc[[2]]],
        ignore_index=True,
    )

    audit_dataframe(corrupted_sample, label="Intentionally Corrupted Test Data")


if __name__ == "__main__":
    main()
