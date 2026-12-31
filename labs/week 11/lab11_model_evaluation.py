"""Lab 11 — Model Evaluation & Validation
Student: Rida Khan | Roll No: 10603 | Semester: 3rd
"""

from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    make_scorer,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

DATA_PATH = Path(__file__).resolve().parent / "data" / "Lab11_equipment_inspections.csv"
TARGET = "needs_inspection"
ID_COLUMN = "record_id"


def build_preprocessor(numeric_features, categorical_features):
    numeric_pipe = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipe = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    return ColumnTransformer(transformers=[
        ("numeric", numeric_pipe, numeric_features),
        ("categorical", categorical_pipe, categorical_features),
    ])


def main():
    # Task 1: Audit
    df = pd.read_csv(DATA_PATH)
    print("=" * 64)
    print("TASK 1: DATASET AUDIT")
    print("=" * 64)
    print("Shape:", df.shape)
    print(df.head(5).to_string(index=False))
    print("\nDtypes:\n", df.dtypes)
    print("\nMissing values:\n", df.isna().sum())
    counts = df[TARGET].value_counts().sort_index()
    pcts = (counts / len(df) * 100).round(2)
    print("\nTarget counts:\n", counts)
    print("Target percentages:\n", pcts)

    X = df.drop(columns=[TARGET, ID_COLUMN])
    y = df[TARGET]

    # Task 2.2: Regression metrics exercise
    actual_hours = [4, 8, 10, 14, 18]
    predicted_hours = [5, 7, 13, 10, 20]
    mae = mean_absolute_error(actual_hours, predicted_hours)
    rmse = float(np.sqrt(mean_squared_error(actual_hours, predicted_hours)))
    r2 = r2_score(actual_hours, predicted_hours)
    print("\n" + "=" * 64)
    print("TASK 2: REGRESSION METRICS EXERCISE")
    print("=" * 64)
    print(f"MAE: {mae:.3f} | RMSE: {rmse:.3f} | R2: {r2:.3f}")

    # Task 4: Train/test split (80/20 stratified, untouched until Task 8)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print("\n" + "=" * 64)
    print("TASK 4: TRAIN/TEST SPLIT")
    print("=" * 64)
    print(f"X_train: {X_train.shape}, X_test: {X_test.shape}")

    numeric_features = X_train.select_dtypes(include="number").columns.tolist()
    categorical_features = [c for c in X_train.columns if c not in numeric_features]
    preprocessor = build_preprocessor(numeric_features, categorical_features)

    # Task 5: Stratified 5-fold CV comparison
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scoring = {
        "recall": "recall",
        "precision": make_scorer(precision_score, zero_division=0),
        "f1": "f1",
        "balanced_accuracy": "balanced_accuracy",
        "roc_auc": "roc_auc",
    }

    candidates = {
        "Dummy baseline": Pipeline([("prep", preprocessor), ("clf", DummyClassifier(strategy="most_frequent"))]),
        "Logistic regression": Pipeline([("prep", preprocessor), ("clf", LogisticRegression(max_iter=1000))]),
        "Decision tree": Pipeline([("prep", preprocessor), ("clf", DecisionTreeClassifier(max_depth=3, random_state=42))]),
        "Random forest": Pipeline([("prep", preprocessor), ("clf", RandomForestClassifier(n_estimators=200, min_samples_leaf=3, random_state=42))]),
    }

    print("\n" + "=" * 64)
    print("TASK 5: CROSS-VALIDATION COMPARISON")
    print("=" * 64)
    cv_results = {}
    for name, pipe in candidates.items():
        res = cross_validate(pipe, X_train, y_train, cv=cv, scoring=scoring, return_train_score=True)
        cv_results[name] = res
        print(
            f"{name:20s} | "
            f"Recall: {res['test_recall'].mean():.3f}±{res['test_recall'].std():.3f} "
            f"(train {res['train_recall'].mean():.3f}) | "
            f"Prec: {res['test_precision'].mean():.3f}±{res['test_precision'].std():.3f} | "
            f"F1: {res['test_f1'].mean():.3f}±{res['test_f1'].std():.3f} | "
            f"BalAcc: {res['test_balanced_accuracy'].mean():.3f} | "
            f"AUC: {res['test_roc_auc'].mean():.3f}"
        )

    # Task 6: Underfitting / Overfitting analysis
    print("\n" + "=" * 64)
    print("TASK 6: DECISION TREE COMPLEXITY")
    print("=" * 64)
    for depth in [1, 3, None]:
        tree_pipe = Pipeline([("prep", preprocessor), ("clf", DecisionTreeClassifier(max_depth=depth, random_state=42))])
        res = cross_validate(tree_pipe, X_train, y_train, cv=cv, scoring={"recall": "recall", "f1": "f1"}, return_train_score=True)
        print(
            f"max_depth={str(depth):4s} | "
            f"Train Recall: {res['train_recall'].mean():.3f}, CV Recall: {res['test_recall'].mean():.3f} | "
            f"Train F1: {res['train_f1'].mean():.3f}, CV F1: {res['test_f1'].mean():.3f}"
        )

    # Task 7A: Feature engineering (interaction term)
    X_train_fe = X_train.copy()
    X_train_fe["temperature_vibration_interaction"] = (
        X_train_fe["temperature_c"] * X_train_fe["vibration_mm_s"]
    )
    num_fe = numeric_features + ["temperature_vibration_interaction"]
    prep_fe = build_preprocessor(num_fe, categorical_features)
    pipe_fe = Pipeline([("prep", prep_fe), ("clf", LogisticRegression(max_iter=1000))])
    res_fe = cross_validate(pipe_fe, X_train_fe, y_train, cv=cv, scoring=scoring)
    print("\n" + "=" * 64)
    print("TASK 7A: FEATURE ENGINEERING (INTERACTION)")
    print("=" * 64)
    print(f"With interaction | Recall: {res_fe['test_recall'].mean():.3f}, Prec: {res_fe['test_precision'].mean():.3f}, F1: {res_fe['test_f1'].mean():.3f}, AUC: {res_fe['test_roc_auc'].mean():.3f}")

    # Task 7B: Feature selection inside pipeline
    pipe_sel = Pipeline([
        ("prep", preprocessor),
        ("select", SelectKBest(score_func=f_classif, k=5)),
        ("clf", LogisticRegression(max_iter=1000)),
    ])
    res_sel = cross_validate(pipe_sel, X_train, y_train, cv=cv, scoring=scoring)
    print("\n" + "=" * 64)
    print("TASK 7B: SELECTKBEST(k=5) INSIDE PIPELINE")
    print("=" * 64)
    print(f"SelectKBest(k=5) | Recall: {res_sel['test_recall'].mean():.3f}, Prec: {res_sel['test_precision'].mean():.3f}, F1: {res_sel['test_f1'].mean():.3f}, AUC: {res_sel['test_roc_auc'].mean():.3f}")

    # Task 8: Select best CV recall workflow and evaluate ONCE on X_test
    best_name = max(candidates.keys(), key=lambda k: cv_results[k]["test_recall"].mean())
    selected_pipeline = candidates[best_name]
    selected_pipeline.fit(X_train, y_train)
    test_pred = selected_pipeline.predict(X_test)
    test_proba = selected_pipeline.predict_proba(X_test)[:, 1]

    print("\n" + "=" * 64)
    print(f"TASK 8: FINAL TEST EVALUATION ({best_name})")
    print("=" * 64)
    print("Confusion matrix:\n", confusion_matrix(y_test, test_pred))
    print(f"Precision: {precision_score(y_test, test_pred, zero_division=0):.3f}")
    print(f"Recall:    {recall_score(y_test, test_pred, zero_division=0):.3f}")
    print(f"F1:        {f1_score(y_test, test_pred, zero_division=0):.3f}")
    print(f"BalAcc:    {balanced_accuracy_score(y_test, test_pred):.3f}")
    print(f"ROC-AUC:   {roc_auc_score(y_test, test_proba):.3f}")
    print("\nClassification report:\n", classification_report(y_test, test_pred, zero_division=0))

    # Optional Challenge: Permutation importance on X_test
    perm = permutation_importance(selected_pipeline, X_test, y_test, scoring="f1", n_repeats=10, random_state=42)
    imp_df = pd.DataFrame({
        "feature": X_test.columns,
        "importance_mean": perm.importances_mean,
        "importance_std": perm.importances_std,
    }).sort_values("importance_mean", ascending=False)
    print("\nPermutation Importance (F1, 10 repeats):")
    print(imp_df.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
