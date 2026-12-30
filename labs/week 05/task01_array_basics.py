import numpy as np

scores_list = [65, 75, 85, 95]
scores_array = np.array(scores_list)

print("List + list:", scores_list + scores_list)
print("Array + array:", scores_array + scores_array)
print("Scores plus 5:", scores_array + 5)

print("\nArray information")
print("Values:", scores_array)
print("Python type:", type(scores_array))
print("Shape:", scores_array.shape)
print("Dimensions:", scores_array.ndim)
print("Size:", scores_array.size)
print("Dtype:", scores_array.dtype)

print("\nArray creation")
print("Zeros:", np.zeros(5))
print("Ones:", np.ones(5))
print("Even numbers:", np.arange(2, 11, 2))
print("Five equally spaced values:", np.linspace(0, 1, 5))

print("\nThinking questions")
print("List + joins lists, while array + performs element-wise addition.")
print("Shape (4,) means one dimension containing four values.")
print("Lists are useful for mixed data and general-purpose collections.")
