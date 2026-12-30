# Input: Fixed daily expenses and budget.
# Processing: Add expenses, calculate remaining budget, compare with budget.
# Output: Total expense, remaining budget, and budget status.

food_expense = 450
transport_expense = 200
other_expense = 150
daily_budget = 1000

total_expense = food_expense + transport_expense + other_expense
remaining_budget = daily_budget - total_expense

print(f"Total expense: {total_expense}")
print(f"Remaining budget: {remaining_budget}")

if total_expense < daily_budget:
    status = "Within budget"
elif total_expense == daily_budget:
    status = "Exactly at budget"
else:
    status = "Over budget"

print(f"Status: {status}")
