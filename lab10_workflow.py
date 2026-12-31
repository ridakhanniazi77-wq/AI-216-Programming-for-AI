"""Lab 10 — Machine Learning Workflows with scikit-learn
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "Lab10_equipment_inspections.csv"
NEW_DATA_PATH = BASE_DIR / "Lab10_new_equipment_readings.csv"
MODEL_PATH = BASE_DIR / "equipment_inspection_pipeline.joblib"

NUMERIC_FEATURES = [
    "temperature_c",
    "vibration_mm_s",
    "runtime_hours",
    "days_since_service",
]
CATEGORICAL_FEATURES = [
    "site",
    "machine_type",
]


def main():
    df = pd.read_csv(DATA_PATH)
    print("=" * 60)
    print("DATASET OVERVIEW")
    print("=" * 60)
    print("Shape:", df.shape)
    print("Missing values:
", df.isna().sum())
    print("Target distribution:
", df["needs_inspection"].value_counts())

    # Task 1: Features & target
    X = df.drop(columns=["needs_inspection", "record_id"])
    y = df["needs_inspection"]

    # Task 2: Stratified 80/20 split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )

    # Task 3: Baseline model
    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)
    baseline_pred = baseline.predict(X_test)
    print("
--- Task 3: Baseline ---")
    print("Accuracy:", round(accuracy_score(y_test, baseline_pred), 4))
    print(confusion_matrix(y_test, baseline_pred))

    # Task 4: Numeric-only Logistic Regression
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000)),
    ])
    numeric_pipeline.fit(X_train[NUMERIC_FEATURES], y_train)
    num_pred = numeric_pipeline.predict(X_test[NUMERIC_FEATURES])
    print("
--- Task 4: Numeric Logistic Regression ---")
    print("Accuracy:", round(accuracy_score(y_test, num_pred), 4))
    print(classification_report(y_test, num_pred, zero_division=0))

    # Task 5: ColumnTransformer + Pipeline (Logistic Regression)
    numeric_preprocessor = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_preprocessor = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocessor = ColumnTransformer(transformers=[
        ("numeric", numeric_preprocessor, NUMERIC_FEATURES),
        ("categorical", categorical_preprocessor, CATEGORICAL_FEATURES),
    ])

    model_pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000)),
    ])
    model_pipeline.fit(X_train, y_train)
    lr_pred = model_pipeline.predict(X_test)
    print("
--- Task 5: Full Pipeline (Logistic Regression) ---")
    print("Accuracy:", round(accuracy_score(y_test, lr_pred), 4))
    print(confusion_matrix(y_test, lr_pred))
    print(classification_report(y_test, lr_pred, zero_division=0))

    # Task 6: Decision Tree comparison
    tree_pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", DecisionTreeClassifier(max_depth=4, random_state=42)),
    ])
    tree_pipeline.fit(X_train, y_train)
    tree_pred = tree_pipeline.predict(X_test)
    print("
--- Task 6: Decision Tree ---")
    print("Accuracy:", round(accuracy_score(y_test, tree_pred), 4))
    print(confusion_matrix(y_test, tree_pred))
    print(classification_report(y_test, tree_pred, zero_division=0))

    # Task 7: Predict on new equipment records
    new_data = pd.read_csv(NEW_DATA_PATH)
    new_X = new_data.drop(columns=["record_id"])
    new_pred = model_pipeline.predict(new_X)
    results = new_data[["record_id"]].copy()
    results["predicted_needs_inspection"] = new_pred
    print("
--- Task 7: Predictions on New Records ---")
    print(results.to_string(index=False))

    # Task 8: Save & reload full pipeline
    joblib.dump(model_pipeline, MODEL_PATH)
    loaded_pipeline = joblib.load(MODEL_PATH)
    reloaded_pred = loaded_pipeline.predict(new_X)
    assert list(reloaded_pred) == list(new_pred)
    print(f"
--- Task 8: Saved & verified {MODEL_PATH.name} ---")


if __name__ == "__main__":
    main()
