"""Task 5: Descriptive Statistics and Outlier Awareness
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd

from task04_validation import validate_unique_rows

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main():
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    df["source_row"] = df.index + 1
    data_cols = [c for c in df.columns if c != "source_row"]
    dedup = df.drop_duplicates(subset=data_cols, keep="first").drop_duplicates(subset=["observation_id"], keep="first")
    valid_df, _ = validate_unique_rows(dedup)

    valid_df["occupancy_ratio"] = valid_df["occupied_seats"] / valid_df["seat_capacity"]

    print("=" * 60)
    print("TASK 5: DESCRIPTIVE STATISTICS & OUTLIER AWARENESS")
    print("=" * 60)
    cols = ["occupied_seats", "occupancy_ratio", "noise_db", "temperature_c"]
    stats = valid_df[cols].describe().T
    stats["iqr"] = stats["75%"] - stats["25%"]
    print(stats[["count", "mean", "50%", "std", "min", "25%", "75%", "max", "iqr"]].round(3))

    grouped = (
        valid_df.groupby("space_type")
        .agg(
            observations=("observation_id", "size"),
            mean_occupancy_ratio=("occupancy_ratio", "mean"),
            median_occupancy_ratio=("occupancy_ratio", "median"),
            median_noise_db=("noise_db", "median"),
            mean_temperature_c=("temperature_c", "mean"),
        )
        .reset_index()
        .sort_values("space_type")
    )
    print("\nGrouped summary by canonical space_type:")
    print(grouped.round(3).to_string(index=False))

    q1 = valid_df["noise_db"].quantile(0.25)
    q3 = valid_df["noise_db"].quantile(0.75)
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    flagged = valid_df.loc[(valid_df["noise_db"] < lower) | (valid_df["noise_db"] > upper), ["observation_id", "space_type", "noise_db"]]
    print(f"\nIQR Outlier check on noise_db (bounds [{lower:.2f}, {upper:.2f}]):")
    print(flagged.to_string(index=False) if not flagged.empty else "No flagged outliers.")


if __name__ == "__main__":
    main()
