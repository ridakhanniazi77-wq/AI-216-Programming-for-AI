"""Task 5: Data Types and Column Transformations
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"


def main():
    print("=" * 60)
    print("PART A: Numeric Text Is Not Always Numeric")
    print("=" * 60)

    raw_records = pd.DataFrame({
        "species": [" adelie ", "GENTOO", "Adelie", "Chinstrap"],
        "mass_text": ["3750", "4200", "not recorded", None],
    })

    print("\n1. Raw dtypes:")
    print(raw_records.dtypes)
    print("\n   Raw missing values:")
    print(raw_records.isna().sum())

    cleaned_records = raw_records.copy()
    cleaned_records["species"] = cleaned_records["species"].str.strip().str.title()
    cleaned_records["mass_g"] = pd.to_numeric(cleaned_records["mass_text"], errors="coerce")

    print("\nCleaned records:")
    print(cleaned_records)
    print("\nCleaned dtypes:")
    print(cleaned_records.dtypes)
    print("\nNote: 'not recorded' and None became NaN (missing) because errors='coerce' converts unparseable strings to NaN instead of crashing or replacing with 0.")

    print("\n" + "=" * 60)
    print("PART B & C: Feature Columns on Real Dataset")
    print("=" * 60)

    penguins = pd.read_csv(DATA_PATH)
    valid_bill_depth = penguins["bill_depth_mm"].notna() & (penguins["bill_depth_mm"] > 0)

    transformed = penguins.copy().assign(
        body_mass_kg=lambda df: df["body_mass_g"] / 1000.0,
        flipper_length_cm=lambda df: df["flipper_length_mm"] / 10.0,
        bill_ratio=lambda df: (df["bill_length_mm"] / df["bill_depth_mm"]).where(valid_bill_depth),
    )

    new_cols = ["species", "body_mass_kg", "flipper_length_cm", "bill_ratio"]
    print("\nFirst 5 rows of derived columns:")
    print(transformed[new_cols].head(5))
    print("\nData types of derived columns:")
    print(transformed[new_cols].dtypes)


if __name__ == "__main__":
    main()
