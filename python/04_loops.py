"""Module 04: for loops, while loops, break and continue."""
numbers = [3, 7, 2, 9, 4]
total = 0

for number in numbers:
    if number < 0:
        continue
    total += number
print("Total:", total)

attempts = 0
while attempts < 3:
    print("Attempt", attempts + 1)
    attempts += 1
