"""Command-line interface for OpportunityLens."""
import argparse, csv, json
from pathlib import Path
from .engine import evaluate, result_dict

def run(profile_path: Path, opportunities_path: Path, output_path: Path) -> int:
    profile = json.loads(profile_path.read_text(encoding="utf-8"))
    results = []
    with opportunities_path.open(newline="", encoding="utf-8") as source:
        for row in csv.DictReader(source):
            results.append(result_dict(evaluate(profile, row)))
    results.sort(key=lambda x: (x["eligible"], x["score"]), reverse=True)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["opportunity_id","title","provider","score","eligible","deadline_open",
              "matched_skills","missing_skills","flags","reasons"]
    with output_path.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=fields)
        writer.writeheader()
        for item in results:
            writer.writerow({k: json.dumps(v) if isinstance(v, (list, dict)) else v for k,v in item.items()})
    print(f"Analysed {len(results)} listings. Report: {output_path}")
    return 0

def main():
    parser = argparse.ArgumentParser(description="Explainable student opportunity matching")
    parser.add_argument("--profile", type=Path, default=Path("data/student_profile.json"))
    parser.add_argument("--opportunities", type=Path, default=Path("data/opportunities.csv"))
    parser.add_argument("--output", type=Path, default=Path("output/matches.csv"))
    args = parser.parse_args()
    raise SystemExit(run(args.profile, args.opportunities, args.output))

if __name__ == "__main__":
    main()
