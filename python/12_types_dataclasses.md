# 12 — Type hints, dataclasses and clean code

Type hints document expected values and help static-analysis tools. Python does not enforce ordinary annotations at runtime.

```python
def normalise_name(value: str) -> str:
    return value.strip().title()
```

Use dataclasses for small data containers. Prefer descriptive names, small functions, explicit errors, and one clear responsibility per module. Follow PEP 8 and use docstrings for public functions.
