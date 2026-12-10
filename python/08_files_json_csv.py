"""Module 08: file paths, JSON and CSV."""
import csv
import json
from pathlib import Path

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

profile = {"name": "Learner", "skills": ["Python", "SQL"]}
json_path = data_dir / "profile.json"
json_path.write_text(json.dumps(profile, indent=2), encoding="utf-8")
loaded = json.loads(json_path.read_text(encoding="utf-8"))
print(loaded)

csv_path = data_dir / "scores.csv"
with csv_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerow({"name": "Asha", "score": 88})
