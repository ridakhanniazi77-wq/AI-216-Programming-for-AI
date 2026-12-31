"""Task 3: Selecting Rows and Columns
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"


def main():
    penguins = pd.read_csv(DATA_PATH)

    print("=" * 60)
    print("PART A: Column Selection")
    print("=" * 60)

    species_series = penguins["species"]
    selected_df = penguins[["species", "island", "body_mass_g"]]

    print("1. 'species' Series shape:", species_series.shape, "| type:", type(species_series))
    print("2. Three-column DataFrame shape:", selected_df.shape, "| type:", type(selected_df))

    print("\n" + "=" * 60)
    print("PART B: .iloc Versus .loc")
    print("=" * 60)

    print("\n1. First five rows using .iloc:")
    print(penguins.iloc[:5])

    print("\n2. First three rows and first two columns using .iloc:")
    print(penguins.iloc[:3, :2])

    gentoo_subset = penguins.loc[
        penguins["species"] == "Gentoo",
        ["species", "island", "body_mass_g"],
    ]

    print("\n3. Gentoo rows using .loc (first 5 shown):")
    print(gentoo_subset.head(5))

    print("\n4. First 5 index labels of filtered Gentoo result:", list(gentoo_subset.index[:5]))
    print("   Are labels automatically 0, 1, 2, ...?:", list(gentoo_subset.index) == list(range(len(gentoo_subset))))

    first_label = gentoo_subset.index[0]
    print("\n5a. First Gentoo record by position (.iloc[0]):")
    print(gentoo_subset.iloc[0])

    print(f"\n5b. First Gentoo record by actual index label (.loc[{first_label}]):")
    print(gentoo_subset.loc[first_label])

    gentoo_reset = gentoo_subset.reset_index(drop=True)
    print("\n6. Reset-index copy (first 5 index labels):", list(gentoo_reset.index[:5]))
    print(gentoo_reset.head(3))


if __name__ == "__main__":
    main()
