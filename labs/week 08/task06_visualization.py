"""Task 6: Exploratory Data Analysis with Visualizations
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from task04_validation import validate_unique_rows

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "study_space_observations.csv"
PLOTS_DIR = BASE_DIR / "outputs" / "plots"


def main():
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    df["source_row"] = df.index + 1
    data_cols = [c for c in df.columns if c != "source_row"]
    dedup = df.drop_duplicates(subset=data_cols, keep="first").drop_duplicates(subset=["observation_id"], keep="first")
    valid_df, _ = validate_unique_rows(dedup)
    valid_df["occupancy_ratio"] = valid_df["occupied_seats"] / valid_df["seat_capacity"]

    # Plot 1: Histogram of occupancy_ratio
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.hist(valid_df["occupancy_ratio"], bins=10, color="#4C72B0", edgecolor="white")
    ax.set_title("Distribution of Occupancy Ratio (Valid Observations, n=36)")
    ax.set_xlabel("Occupancy Ratio (occupied_seats / seat_capacity)")
    ax.set_ylabel("Number of Observations")
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / "occupancy_ratio_histogram.png", dpi=150)
    plt.close(fig)

    # Plot 2: Boxplot of observed noise_db by space_type
    order = ["quiet", "group", "computer"]
    data_groups = [valid_df.loc[valid_df["space_type"] == st, "noise_db"].dropna() for st in order]
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.boxplot(data_groups, labels=order)
    ax.set_title("Observed Noise Level by Space Type")
    ax.set_xlabel("Canonical Space Type")
    ax.set_ylabel("Noise Level (dB)")
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / "noise_by_space_type_boxplot.png", dpi=150)
    plt.close(fig)

    # Plot 3: Scatter plot temperature_c vs occupancy_ratio
    fig, ax = plt.subplots(figsize=(7, 4.5))
    colors = {"quiet": "#4C72B0", "group": "#DD8452", "computer": "#55A868"}
    for st in order:
        sub = valid_df.loc[(valid_df["space_type"] == st) & valid_df["temperature_c"].notna()]
        ax.scatter(sub["temperature_c"], sub["occupancy_ratio"], label=st, color=colors[st], alpha=0.85, s=55)
    ax.set_title("Temperature vs. Occupancy Ratio by Space Type")
    ax.set_xlabel("Temperature (°C)")
    ax.set_ylabel("Occupancy Ratio")
    ax.legend(title="Space Type")
    fig.tight_layout()
    fig.savefig(PLOTS_DIR / "temperature_vs_occupancy_scatter.png", dpi=150)
    plt.close(fig)

    print("Saved 3 EDA plots to:", PLOTS_DIR)


if __name__ == "__main__":
    main()
