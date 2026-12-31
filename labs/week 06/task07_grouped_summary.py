"""Task 7: Aggregation and Grouped Summaries
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"


def main():
    penguins = pd.read_csv(DATA_PATH)

    print("=" * 60)
    print("PART A: Overall Summaries (Original Unfiltered Dataset)")
    print("=" * 60)

    print(f"1. Total penguin records: {len(penguins)}")
    print(f"2. Average body_mass_g: {penguins['body_mass_g'].mean():.2f}")
    print(f"   Median body_mass_g:  {penguins['body_mass_g'].median():.2f}")
    print(f"3. Min flipper_length_mm: {penguins['flipper_length_mm'].min():.1f}")
    print(f"   Max flipper_length_mm: {penguins['flipper_length_mm'].max():.1f}")
    print(f"4. Non-missing body_mass_g count: {penguins['body_mass_g'].count()}")

    print("\n" + "=" * 60)
    print("PART B: Frequency Tables")
    print("=" * 60)

    species_counts = penguins["species"].value_counts()
    print("\n1. Species counts:")
    print(species_counts)
    print(f"   Sum of species counts: {species_counts.sum()} (Expected: 344)")

    print("\n2. Island counts:")
    print(penguins["island"].value_counts())

    print("\n3. Sex counts (including missing values):")
    print(penguins["sex"].value_counts(dropna=False))

    print("\n" + "=" * 60)
    print("PART C: Grouped Summaries")
    print("=" * 60)

    species_summary = (
        penguins.groupby("species")
        .agg(
            record_count=("species", "size"),
            mean_body_mass_g=("body_mass_g", "mean"),
            mean_flipper_length_mm=("flipper_length_mm", "mean"),
        )
        .reset_index()
        .sort_values(by="mean_body_mass_g", ascending=False)
    )
    print("\n1. Per-species summary (sorted by mean body mass, descending):")
    print(species_summary.to_string(index=False))

    island_summary = (
        penguins.groupby("island")
        .agg(
            observation_count=("island", "size"),
            mean_body_mass_g=("body_mass_g", "mean"),
        )
        .reset_index()
    )
    print("\n2. Per-island summary:")
    print(island_summary.to_string(index=False))

    species_island_summary = (
        penguins.groupby(["species", "island"])
        .agg(
            record_count=("body_mass_g", "size"),
            non_missing_mass_count=("body_mass_g", "count"),
            mean_body_mass_g=("body_mass_g", "mean"),
        )
        .reset_index()
    )
    print("\n3. Species x Island summary (.size() vs .count()):")
    print(species_island_summary.to_string(index=False))


if __name__ == "__main__":
    main()
