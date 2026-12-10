"""
Python Learning — beginner practice
Run with: python lesson_01_basics.py
No third-party packages required.
"""

def calculate_total(prices):
    """Return the sum of a list of numeric prices."""
    return sum(prices)

def average(values):
    """Return None for an empty list rather than dividing by zero."""
    if not values:
        return None
    return sum(values) / len(values)

def count_categories(items):
    """Count how often each category appears."""
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts

if __name__ == "__main__":
    order_prices = [120.0, 250.0, 80.0, 150.0]
    categories = ["Books", "Tech", "Books", "Home", "Tech", "Books"]

    print("Total:", calculate_total(order_prices))
    print("Average:", average(order_prices))
    print("Category counts:", count_categories(categories))

    # Small practice tasks:
    # 1. Add a function that returns the largest price.
    # 2. Ignore negative prices and explain why.
    # 3. Sort category counts from highest to lowest.
