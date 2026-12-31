"""Task 3: Exact Duplicates vs Conflicting Identifiers
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main():
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    df["source_row"] = df.index + 1

    print("=" * 60)
    print("TASK 3: EXACT DUPLICATES VS CONFLICTING IDS")
    print("=" * 60)
    print(f"Original dataset: {len(df)} rows")

    data_cols = [c for c in df.columns if c != "source_row"]
    exact_mask = df.duplicated(subset=data_cols, keep="first")
    print(f"Exact duplicate rows ({int(exact_mask.sum())}):")
    print(df.loc[exact_mask, ["source_row", "observation_id", "space_id"]].to_string(index=False))

    after_exact = df.loc[~exact_mask].copy()
    print(f"After exact-row deduplication: {len(after_exact)} rows")

    conflict_mask = after_exact.duplicated(subset=["observation_id"], keep="first")
    print(f"\nConflicting observation_id rows ({int(conflict_mask.sum())}):")
    print(after_exact.loc[conflict_mask, ["source_row", "observation_id", "space_id", "occupied_seats"]].to_string(index=False))

    after_conflicts = after_exact.loc[~conflict_mask].copy()
    print(f"After resolving conflicting IDs: {len(after_conflicts)} rows")

    repeat_space = after_conflicts["space_id"].value_counts().index[0]
    print(f"\nLegitimate repeated observations for space_id={repeat_space} (different observation_ids/dates):")
    print(after_conflicts.loc[after_conflicts["space_id"] == repeat_space, ["observation_id", "space_id", "observed_date", "hour"]].head(3).to_string(index=False))


if __name__ == "__main__":
    main()
