"""Task 4: Categories, Types, and Domain Validation
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"
CATEGORY_ALIASES = {
    "quiet": "quiet",
    "quiet zone": "quiet",
    "group": "group",
    "group study": "group",
    "computer": "computer",
    "computer lab": "computer",
}


def validate_unique_rows(df: pd.DataFrame):
    valid_indices = []
    rejected = []

    for idx, row in df.iterrows():
        reasons = []
        obs_id = str(row["observation_id"]).strip() if pd.notna(row["observation_id"]) else "UNKNOWN"
        raw_type = str(row["space_type"]).strip().lower() if pd.notna(row["space_type"]) else ""
        if raw_type not in CATEGORY_ALIASES:
            reasons.append(f"unknown_category:{raw_type}")

        # Required whole-number fields
        for col in ["hour", "occupied_seats", "seat_capacity"]:
            if pd.isna(row[col]):
                reasons.append(f"missing_required:{col}")

        hour = pd.to_numeric(row["hour"], errors="coerce")
        occ = pd.to_numeric(row["occupied_seats"], errors="coerce")
        cap = pd.to_numeric(row["seat_capacity"], errors="coerce")

        if pd.notna(hour) and not (0 <= hour <= 23):
            reasons.append("invalid_hour")
        if pd.notna(cap) and cap <= 0:
            reasons.append("invalid_seat_capacity")
        if pd.notna(occ) and pd.notna(cap) and (occ < 0 or occ > cap):
            reasons.append("occupied_out_of_range")

        noise = pd.to_numeric(row["noise_db"], errors="coerce")
        if pd.notna(row["noise_db"]) and (pd.isna(noise) or not (20 <= noise <= 100)):
            reasons.append("invalid_noise_db")

        temp = pd.to_numeric(row["temperature_c"], errors="coerce")
        if pd.notna(row["temperature_c"]) and (pd.isna(temp) or not (15 <= temp <= 40)):
            reasons.append("invalid_temperature_c")

        if reasons:
            rejected.append({
                "observation_id": obs_id,
                "source_row": int(row["source_row"]),
                "reason": "; ".join(reasons),
            })
        else:
            valid_indices.append(idx)

    valid_df = df.loc[valid_indices].copy()
    valid_df["space_type"] = valid_df["space_type"].str.strip().str.lower().map(CATEGORY_ALIASES)
    return valid_df, pd.DataFrame(rejected)


def main():
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    df["source_row"] = df.index + 1
    data_cols = [c for c in df.columns if c != "source_row"]
    dedup = df.drop_duplicates(subset=data_cols, keep="first").drop_duplicates(subset=["observation_id"], keep="first")

    valid_df, rejected_df = validate_unique_rows(dedup)

    print("=" * 60)
    print("TASK 4: CATEGORY NORMALIZATION & DOMAIN VALIDATION")
    print("=" * 60)
    print(f"Unique observations after duplicate handling: {len(dedup)}")
    print(f"Invalid unique observations: {len(rejected_df)}")
    print(f"Valid unique observations:   {len(valid_df)}")
    print("\nRejected unique rows:")
    print(rejected_df.to_string(index=False))


if __name__ == "__main__":
    main()
