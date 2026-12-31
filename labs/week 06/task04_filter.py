"""Task 4: Filtering Real Records
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
HEAVY_MASS_G = 4500


def main():
    penguins = pd.read_csv(DATA_PATH)

    print("=" * 60)
    print("PART A: Single Conditions")
    print("=" * 60)

    biscoe_penguins = penguins.loc[penguins["island"] == "Biscoe"]
    heavy_penguins = penguins.loc[penguins["body_mass_g"] >= HEAVY_MASS_G]
    adelie_penguins = penguins.loc[penguins["species"] == "Adelie"]

    print(f"\n1. Biscoe island penguins: {len(biscoe_penguins)} records")
    print(biscoe_penguins.head(3))

    print(f"\n2. Penguins with body_mass_g >= {HEAVY_MASS_G}: {len(heavy_penguins)} records")
    print(heavy_penguins.head(3))

    print(f"\n3. Adelie penguins: {len(adelie_penguins)} records")
    print(adelie_penguins.head(3))

    print("\n" + "=" * 60)
    print("PART B: Compound Conditions")
    print("=" * 60)

    heavy_gentoo = penguins.loc[
        (penguins["species"] == "Gentoo") & (penguins["body_mass_g"] >= 5000)
    ]
    dream_or_biscoe = penguins.loc[
        penguins["island"].isin(["Dream", "Biscoe"])
    ]
    long_flipper_lighter = penguins.loc[
        (penguins["flipper_length_mm"] >= 200) & (penguins["body_mass_g"] < HEAVY_MASS_G)
    ]

    print(f"\n1. Gentoo with body_mass_g >= 5000: {len(heavy_gentoo)} records")
    print(heavy_gentoo.head(3))

    print(f"\n2. Island is Dream or Biscoe (using .isin()): {len(dream_or_biscoe)} records")
    print(dream_or_biscoe.head(3))

    print(f"\n3. flipper_length_mm >= 200 and body_mass_g < {HEAVY_MASS_G}: {len(long_flipper_lighter)} records")
    print(long_flipper_lighter.head(3))

    print("\n" + "=" * 60)
    print("PART C: Safe Subset with .copy()")
    print("=" * 60)

    biscoe_copy = biscoe_penguins.copy()
    biscoe_copy["heavy_penguin"] = biscoe_copy["body_mass_g"] >= HEAVY_MASS_G

    print("Added 'heavy_penguin' to biscoe_copy.")
    print("Is 'heavy_penguin' in biscoe_copy.columns?:", "heavy_penguin" in biscoe_copy.columns)
    print("Is 'heavy_penguin' in original penguins.columns?:", "heavy_penguin" in penguins.columns)
    print(biscoe_copy[["species", "island", "body_mass_g", "heavy_penguin"]].head(5))


if __name__ == "__main__":
    main()
