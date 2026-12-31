# Lab 11 — Model Evaluation & Validation

**Student Name:** Rida Khan  
**Roll Number:** 10603  
**Semester:** 3rd Semester (Fall 2026)  
**Course:** AI-216 — Programming for Artificial Intelligence

---

## Prediction Problem
- **Target:** `needs_inspection` (`0` = no inspection required, `1` = inspection required)
- **Positive class:** `1`
- **False positive:** Predicting `1` when the actual label is `0` (unnecessary inspection alert).
- **False negative:** Predicting `0` when the actual label is `1` (missed equipment record requiring inspection).
- **Primary metric and justification:** Recall for class `1`, with precision as a secondary metric (plus F1, balanced accuracy, ROC-AUC, and confusion matrix).

## Dataset Audit
- **Shape:** 240 rows × 8 columns
- **Target counts:** class `0` = 159 (66.25%), class `1` = 81 (33.75%)
- **Missing values:** `site` (4), `machine_type` (5), `temperature_c` (12), `vibration_mm_s` (10), `runtime_hours` (0), `days_since_service` (8), `needs_inspection` (0)
- **Features excluded and why:** `record_id` (identifier, no generalizable physical signal) and `needs_inspection` (target, prevents leakage).

## Data Split
- **Split strategy:** 80/20 stratified train/test split (`random_state=42`, `stratify=y`)
- **Training rows:** 192
- **Test rows:** 48
- **Why stratification was used:** Preserves the class ratio across both splits.

## How to Run
```bash
python labs/week11/lab11_model_evaluation.py
```

## Limitations & AI Engineering Relevance
- Synthetic teaching dataset; does not validate real-world maintenance safety.
- Leakage-safe preprocessing (`ColumnTransformer` + `Pipeline`) and feature selection (`SelectKBest`) are fitted strictly inside cross-validation folds.
- The final test set is evaluated once after model selection.
