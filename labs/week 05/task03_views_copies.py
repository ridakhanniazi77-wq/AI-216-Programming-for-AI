import numpy as np

readings = np.array([10, 20, 30, 40, 50])
view = readings[:3]
view[0] = 99
print("Slice view:", view)
print("Original after changing view:", readings)

readings = np.array([10, 20, 30, 40, 50])
independent_copy = readings[:3].copy()
independent_copy[0] = 99
print("\nIndependent copy:", independent_copy)
print("Original after changing copy:", readings)

matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
matrix_view = matrix[:2, :2]
matrix_copy = matrix[:2, :2].copy()
matrix_view[0, 0] = 100
matrix_copy[0, 1] = 200
print("\nMatrix after changing view:\n", matrix)
print("Independent matrix copy:\n", matrix_copy)

print("\nExplanation:")
print("b = a creates another reference to the same array.")
print("b = a[:3] usually creates a view, so changes can affect a.")
print("b = a[:3].copy() creates independent data.")
