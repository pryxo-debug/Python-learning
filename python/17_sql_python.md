# 17 — SQL from Python

Learn SELECT, WHERE, GROUP BY, JOIN, aggregate functions, subqueries and indexes before connecting Python.

The standard-library `sqlite3` module is enough to practise locally:
```python
import sqlite3

with sqlite3.connect("practice.db") as connection:
    connection.execute("CREATE TABLE IF NOT EXISTS sales (item TEXT, amount REAL)")
    connection.execute("INSERT INTO sales VALUES (?, ?)", ("Notebook", 25.0))
    rows = connection.execute("SELECT item, amount FROM sales WHERE amount > ?", (10,)).fetchall()
    print(rows)
```
Always use parameterised queries. Never build SQL by concatenating untrusted user input.
