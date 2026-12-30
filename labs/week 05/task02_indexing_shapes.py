import numpy as np

sensor_features = np.array([
    [20.0, 45.0, 0.30],
    [24.0, 52.0, 0.55],
    [27.0, 61.0, 0.70],
    [30.0, 72.0, 0.85]
])

print("Matrix:\n", sensor_features)
print("Shape:", sensor_features.shape)
print("Dimensions:", sensor_features.ndim)
print("Size:", sensor_features.size)
print("Dtype:", sensor_features.dtype)
print("Rows represent observations; columns represent temperature, humidity, vibration.")

print("\nFirst observation:", sensor_features[0])
print("Final vibration score:", sensor_features[-1, 2])
temperatures = sensor_features[:, 0]
humidity_column = sensor_features[:, 1:2]
print("Temperatures:", temperatures, "shape:", temperatures.shape)
print("Humidity column:\n", humidity_column, "shape:", humidity_column.shape)
print("First three observations:\n", sensor_features[:3])
print("Last two feature columns:\n", sensor_features[:, 1:])

values = np.arange(1, 13)
print("\nReshaped (4, 3):\n", values.reshape(4, 3))
single_feature = np.array([10, 20, 30, 40])
print("Single feature as (4, 1):\n", single_feature.reshape(4, 1))
