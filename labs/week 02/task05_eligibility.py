# Input: Applicant age, programming score, and prerequisite status.
# Processing: Check every eligibility requirement independently.
# Output: Eligibility result and all requirements not met.

applicants = [
    {"name": "Applicant 1", "age": 19, "score": 72, "prerequisite": True},
    {"name": "Applicant 2", "age": 18, "score": 60, "prerequisite": True},
    {"name": "Applicant 3", "age": 17, "score": 55, "prerequisite": False},
]

for applicant in applicants:
    print(f"\n{applicant['name']}")
    failures = []

    if applicant["age"] < 18:
        failures.append("Age requirement not met")
    if applicant["score"] < 60:
        failures.append("Programming score requirement not met")
    if not applicant["prerequisite"]:
        failures.append("Prerequisite course not completed")

    if not failures:
        print("Result: Eligible")
    else:
        print("Result: Not eligible")
        for failure in failures:
            print(f"- {failure}")
