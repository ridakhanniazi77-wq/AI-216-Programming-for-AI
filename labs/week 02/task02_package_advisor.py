# Input: Internet data usage in GB.
# Processing: Convert usage to float and apply package rules.
# Output: Recommended package or an invalid-usage message.

usage = float(input("Enter data usage in GB: "))

if usage < 0:
    print("Invalid — usage cannot be negative")
elif usage <= 5:
    print("Recommended package: Basic")
elif usage <= 15:
    print("Recommended package: Standard")
else:
    print("Recommended package: Premium")
