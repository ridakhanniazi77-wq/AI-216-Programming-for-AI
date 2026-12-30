# Optional challenge: Menu using a while loop.
# Input: Menu choice and values requested by the selected operation.
# Processing: Call reusable functions for pass/fail and percentage.
# Output: Result of the selected operation until the user exits.

def is_passing(score, passing_score):
    return score >= passing_score


def calculate_percentage(obtained, total):
    if total == 0:
        return 0
    return (obtained / total) * 100


choice = ""

while choice != "3":
    print("\n1. Check pass/fail")
    print("2. Calculate percentage")
    print("3. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        score = float(input("Enter score: "))
        passing_score = float(input("Enter passing score: "))
        if is_passing(score, passing_score):
            print("Result: Pass")
        else:
            print("Result: Fail")
    elif choice == "2":
        obtained = float(input("Enter obtained marks: "))
        total = float(input("Enter total marks: "))
        print(f"Percentage: {calculate_percentage(obtained, total):.2f}%")
    elif choice == "3":
        print("Exiting the program.")
    else:
        print("Invalid choice. Please select 1, 2, or 3.")
