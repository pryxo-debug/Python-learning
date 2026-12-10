"""Module 06: functions, arguments, return values and scope."""
def calculate_average(values: list[float]) -> float:
    if not values:
        raise ValueError("At least one value is required")
    return sum(values) / len(values)

def greet(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"

if __name__ == "__main__":
    print(greet("Python learner"))
    print("Average:", calculate_average([70, 80, 90]))
