# Lab 05 — NumPy & Numerical Computing for AI

**Student:** Rida Khan  
**Semester:** 3rd Semester  
**Registration / Roll No.:** 10603  
**Course:** AI-216 — Programming for Artificial Intelligence  
**Week:** 05

## Environment
- Python: 3.x
- Library: NumPy

Install NumPy if required:

```powershell
python -m pip install numpy
```

## Concepts Practiced
- NumPy arrays, dimensions, shape, size, and dtype
- Indexing, slicing, and reshaping
- Views, aliases, and independent copies
- Vectorization and numerical data types
- Broadcasting and axis-based aggregation
- Boolean masks and `np.where()`
- Feature scaling and weighted calculations
- Modular sensor feature preparation

## Tasks
1. `task01_array_basics.py` — list and array operations
2. `task02_indexing_shapes.py` — indexing, slicing, and reshaping
3. `task03_views_copies.py` — views and copies
4. `task04_vectorization.py` — vectorized calculations and dtypes
5. `task05_broadcasting_aggregation.py` — broadcasting and aggregation
6. `task06_masks_conditions.py` — validation masks and classification
7. `task07_feature_calculations.py` — scaling and weighted scores
8. `task08_sensor_pipeline/` — integrated sensor workflow

## Important Shape Reasoning
- The sensor feature matrix has shape `(4, 3)`: four observations and three features.
- `sensor_features[:, 0]` has shape `(4,)`, while `sensor_features[:, 1:2]` has shape `(4, 1)`.
- `features.mean(axis=0)` has shape `(3,)`, giving one mean per feature.
- The sensor pipeline starts with `(8, 3)` and retains five valid rows, producing `(5, 3)`.

## View vs Copy
A variable assignment such as `b = a` creates another reference to the same array. A slice such as `a[:3]` normally creates a view that can share data with the original. Using `a[:3].copy()` creates independent data, so editing the copy does not change the original array.

## Vectorization
The temperature conversion in Task 4 is implemented both with a Python loop and with one NumPy expression. Vectorization applies the operation to the array without writing an explicit Python loop.

## Sensor Pipeline Design
- `clean_sensor_rows()` checks all three sensor ranges and returns valid rows in a new array.
- `summarize_features()` calculates column-wise means, minimums, and maximums.
- `minmax_scale()` scales each feature column and safely handles constant columns.
- `flag_for_review()` flags a row when temperature is above 27 or vibration is at least 0.70.
- Empty input is rejected by the summary and scaling functions because those calculations need at least one observation.

## Expected Verification
- Raw data shape: `(8, 3)`
- Valid data shape: `(5, 3)`
- Invalid rows: `3`
- Review flags: `3`
- Scaled data shape: `(5, 3)`

## AI Engineering Relevance
NumPy provides a clear way to represent numerical observations and perform feature-wise calculations. These operations are useful in data validation and preprocessing before numerical data is passed to later analysis or machine-learning workflows.

## Challenges and Debugging
A common challenge is matching array shapes during broadcasting. Checking `.shape` before an operation helps identify whether an array represents rows or columns. Constant features also need special handling to avoid division by zero.

## AI Usage Log
- **Tool used:** ChatGPT
- **What I asked:** Help prepare and explain the Week 5 NumPy lab tasks.
- **What I used:** Code structure and explanations for the required NumPy concepts.
- **What I verified or changed myself:** Run each script, review the outputs, and make sure I can explain the operations before submission.
