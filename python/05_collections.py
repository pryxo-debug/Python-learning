"""Module 05: list, tuple, set and dictionary."""
skills = ["Python", "SQL", "Excel"]
skills.append("Power BI")
print("First skill:", skills[0])

coordinates = (28.6, 77.2)  # tuple: immutable sequence
unique_skills = set(skills)  # set: unique values

profile = {"name": "Student", "skills": sorted(unique_skills)}
profile["active"] = True
print(profile)
