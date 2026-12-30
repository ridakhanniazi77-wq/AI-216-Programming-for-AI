# Input: A list of temperature readings in Celsius.
# Processing: Classify each reading and count each category.
# Output: Each reading's category and a final summary.

temperatures = [21.5, 29.0, 32.5, 18.0, 35.2, 27.8, 14.0]

below_normal_count = 0
normal_count = 0
high_count = 0

for temperature in temperatures:
    if temperature < 15:
        category = "Below Normal"
        below_normal_count += 1
    elif temperature <= 30:
        category = "Normal"
        normal_count += 1
    else:
        category = "High"
        high_count += 1

    print(f"{temperature:.1f}°C: {category}")

print("\nTemperature summary:")
print(f"Below Normal: {below_normal_count}")
print(f"Normal: {normal_count}")
print(f"High: {high_count}")
