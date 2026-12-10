# 14 — HTTP and APIs

An API lets programs exchange structured data. HTTP methods commonly include GET (read), POST (create), PUT/PATCH (update) and DELETE (remove).

A JSON API response is not automatically trustworthy: validate status codes, schema, dates, source and errors. Never hard-code secret API keys in source code. Use environment variables and keep local `.env` files out of Git.

Optional Requests example:
```python
import requests
response = requests.get("https://api.github.com", timeout=10)
response.raise_for_status()
print(response.json())
```
