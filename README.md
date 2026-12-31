# Lab 10 — Machine Learning Workflows

**Student Name:** Rida Khan  
**Roll Number:** 10603  
**Semester:** 3rd Semester (Fall 2026)  
**Course:** AI-216 — Programming for Artificial Intelligence

---

## How to Run
```bash
python lab10/lab10_workflow.py
```

## Dataset & Feature Contract
- **Labelled file:** `Lab10_equipment_inspections.csv` (120 synthetic rows × 8 columns).
- **Target:** `needs_inspection` (0/1).
- **Excluded from `X`:** `needs_inspection` (target) and `record_id` (identifier).
- **Numeric features:** `temperature_c`, `vibration_mm_s`, `runtime_hours`, `days_since_service` (median imputation + `StandardScaler`).
- **Categorical features:** `site`, `machine_type` (most-frequent imputation + `OneHotEncoder(handle_unknown="ignore")`).
- **Inference file:** `Lab10_new_equipment_readings.csv` (5 unlabeled records, including unseen `Site-D` and missing values).

## Key Answers & Reflection
- **Target/ID exclusion:** Including `needs_inspection` causes target leakage; `record_id` is an arbitrary identifier without generalizable physical meaning.
- **Stratified split:** `stratify=y` preserves class proportions across train (80%) and test (20%) sets.
- **Pipeline & `ColumnTransformer`:** Keeps preprocessing and estimation in one object, prevents data leakage during fitting, and applies identical transformations at inference time.
- **Maintenance error costs:** A false negative (missing a machine that actually needs inspection) is generally more serious than a false positive in preventive maintenance.
- **Saved artifact:** `equipment_inspection_pipeline.joblib` stores both preprocessing and the classifier so inference can run without retraining.
