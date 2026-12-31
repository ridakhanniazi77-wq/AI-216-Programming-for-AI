"""Task 1: From Python Collections to Pandas
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

import pandas as pd


def main():
    print("=" * 60)
    print("PART A: Creating and Inspecting a Pandas Series")
    print("=" * 60)

    model_names = ["baseline", "decision_tree", "linear"]
    accuracy_values = [0.79, 0.87, 0.84]

    accuracy_series = pd.Series(accuracy_values, index=model_names, name="accuracy")

    print("\n1. Accuracy Series:")
    print(accuracy_series)

    print("\n2. Accuracy for 'decision_tree':", accuracy_series["decision_tree"])
    print("3. Mean accuracy:", round(accuracy_series.mean(), 4))
    print("4. Series index:", list(accuracy_series.index))
    print("   Series dtype:", accuracy_series.dtype)

    print("\n" + "=" * 60)
    print("PART B: Creating and Inspecting a Pandas DataFrame")
    print("=" * 60)

    experiments = [
        {"model": "baseline", "accuracy": 0.79, "latency_ms": 55},
        {"model": "decision_tree", "accuracy": 0.87, "latency_ms": 120},
        {"model": "linear", "accuracy": 0.84, "latency_ms": 68},
    ]

    df_experiments = pd.DataFrame(experiments)

    print("\n1. Full DataFrame:")
    print(df_experiments)

    print("\n2. Shape:", df_experiments.shape)
    print("   Columns:", list(df_experiments.columns))

    acc_as_series = df_experiments["accuracy"]
    acc_as_df = df_experiments[["accuracy"]]

    print("\n3. 'accuracy' as a Series:")
    print(acc_as_series)
    print("   Python type:", type(acc_as_series))

    print("\n4. 'accuracy' as a one-column DataFrame:")
    print(acc_as_df)
    print("   Python type:", type(acc_as_df))


if __name__ == "__main__":
    main()
