"""Module 07: comprehensions, enumerate, zip and generators."""
scores = [45, 82, 91, 67, 78]
passed = [score for score in scores if score >= 60]
squared = {n: n * n for n in range(1, 6)}
print(passed)
print(squared)

for index, score in enumerate(scores, start=1):
    print(index, score)

names = ["Asha", "Ravi", "Meera"]
for name, score in zip(names, scores):
    print(name, score)

def countdown(start: int):
    while start > 0:
        yield start
        start -= 1
