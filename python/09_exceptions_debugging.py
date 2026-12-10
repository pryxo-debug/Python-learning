"""Module 09: exception handling and debugging."""
def safe_divide(a: float, b: float) -> float:
    try:
        return a / b
    except ZeroDivisionError as error:
        raise ValueError("The denominator must not be zero") from error

if __name__ == "__main__":
    try:
        print(safe_divide(10, 0))
    except ValueError as error:
        print("Input problem:", error)
