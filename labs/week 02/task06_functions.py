# Input: Sample values passed to three reusable functions.
# Processing: Calculate a percentage, check passing status, and count values.
# Output: Returned results printed for demonstration.

def calculate_percentage(obtained, total):
    if total == 0:
        return 0
    return (obtained / total) * 100


def is_passing(score, passing_score):
    return score >= passing_score


def count_values_above_threshold(values, threshold):
    count = 0
    for value in values:
        if value >= threshold:
            count += 1
    return count


print(calculate_percentage(423, 500))  # 84.6
print(is_passing(50, 50))              # True
print(is_passing(49, 50))              # False
print(count_values_above_threshold(
    [0.72, 0.81, 0.88, 0.91, 0.67, 0.86, 0.79], 0.85
))  # 3
