# 16 — Data visualisation

Use Matplotlib for charts and Pandas for quick exploratory analysis.

```python
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar"]
sales = [120, 145, 132]
plt.plot(months, sales, marker="o")
plt.title("Monthly sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()
```

Choose charts based on the question: line for trends, bar for category comparisons, histogram for distributions, scatter for relationships. Label units and avoid misleading axes.
