# Input: Model scores and a target threshold.
# Processing: Count scores meeting/below the target and calculate statistics.
# Output: Counts, average score, and percentage meeting the target.

scores = [0.72, 0.81, 0.88, 0.91, 0.67, 0.86, 0.79]
threshold = 0.85

meeting_target = 0
below_target = 0
total_score = 0

for score in scores:
    total_score += score
    if score >= threshold:
        meeting_target += 1
    else:
        below_target += 1

if len(scores) == 0:
    print("No scores are available for analysis.")
else:
    average_score = total_score / len(scores)
    percentage = (meeting_target / len(scores)) * 100

    print(f"Meeting target (>= {threshold:.2f}): {meeting_target}")
    print(f"Below target: {below_target}")
    print(f"Average score: {average_score:.2f}")
    print(f"Percentage meeting target: {percentage:.2f}%")

# Reusable function logic would allow the same analysis to be applied
# to different score lists without repeating the code.
