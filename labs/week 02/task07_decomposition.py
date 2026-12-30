# Problem: Monitor response times of an AI service.
# Inputs: A list of response times measured in milliseconds.
# Rules: Fast <= 300; Acceptable 300 < time <= 700; Slow > 700.
# Repetition: Check every response time using a loop.
# Outputs: Category for each reading and a summary of category counts.

response_times = [250, 420, 180, 900, 310, 1500, 275]

fast_count = 0
acceptable_count = 0
slow_count = 0

for response_time in response_times:
    if response_time <= 300:
        category = "Fast"
        fast_count += 1
    elif response_time <= 700:
        category = "Acceptable"
        acceptable_count += 1
    else:
        category = "Slow"
        slow_count += 1

    print(f"{response_time} ms: {category}")

print("\nAI service response summary:")
print(f"Fast: {fast_count}")
print(f"Acceptable: {acceptable_count}")
print(f"Slow: {slow_count}")
