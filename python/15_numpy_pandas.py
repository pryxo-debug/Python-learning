"""Module 15: introductory NumPy and Pandas examples."""
try:
    import numpy as np
    import pandas as pd
except ImportError as error:
    raise SystemExit("Install optional packages: python -m pip install numpy pandas") from error

values = np.array([10, 20, 30, 40])
print("Mean:", values.mean())

frame = pd.DataFrame({
    "product": ["A", "B", "C"],
    "sales": [1200, 900, 1600],
    "region": ["North", "South", "North"],
})
print(frame.groupby("region", as_index=False)["sales"].sum())
