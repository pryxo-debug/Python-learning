"""Module 01: variables, built-in types, input/output and operators."""
from decimal import Decimal

name = "Preet"                 # str
age = 17                       # int (example value)
height_m = 1.60                # float
is_learning = True             # bool
fees = Decimal("1250.50")     # Decimal for exact decimal arithmetic

print(f"{name} is learning Python.")
print(type(age).__name__, type(height_m).__name__, type(is_learning).__name__)

# Arithmetic: + - * / // % **
print("10 // 3 =", 10 // 3)
print("10 % 3 =", 10 % 3)

# Comparisons produce bool values.
print("Is age at least 18?", age >= 18)

# Safe input conversion: validate user input before using it.
raw_number = "42"
number = int(raw_number)
print("Parsed number squared:", number ** 2)
