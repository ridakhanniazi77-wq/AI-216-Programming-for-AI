import numpy as np

feature_matrix = np.array([
    [10.0, 100.0, 5.0],
    [20.0, 150.0, 5.0],
    [30.0, 200.0, 5.0],
    [40.0, 250.0, 5.0]
])

column_min = feature_matrix.min(axis=0)
column_max = feature_matrix.max(axis=0)
column_span = column_max - column_min
safe_span = np.where(column_span == 0, 1, column_span)
scaled = (feature_matrix - column_min) / safe_span
scaled[:, column_span == 0] = 0.0

print("Column minimums:", column_min)
print("Column maximums:", column_max)
print("Column spans:", column_span)
print("Scaled matrix:\n", scaled)
print("Same shape:", scaled.shape == feature_matrix.shape)
print("All finite:", np.isfinite(scaled).all())
print("The constant feature is set to zero because it has no variation to scale.")

features = np.array([[1.0, 2.0], [2.0, 3.0], [3.0, 4.0]])
weights = np.array([0.4, 0.6])
bias = 0.5
weighted_scores = features @ weights + bias
print("\nWeighted scores:", weighted_scores)
print("Result shape:", weighted_scores.shape)
print("The @ operator calculates a weighted sum for each sample; * multiplies elements separately.")
