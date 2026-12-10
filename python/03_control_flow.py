"""Module 03: conditions and Boolean logic."""
score = 76

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "Needs improvement"

print("Grade:", grade)

has_profile = True
deadline_open = True
eligible = has_profile and deadline_open
print("Can apply:", eligible)
