"""Run the workflow against the supplied synthetic CSV."""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from agent_workflow import route_case

def main():
    parser = argparse.ArgumentParser(description="Run the local support-triage agent workflow.")
    parser.add_argument("--input", default="data/practice-data-original.csv")
    parser.add_argument("--output", default="outputs/routed-cases.csv")
    args = parser.parse_args()
    base = Path(__file__).resolve().parent
    with (base / args.input).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows:
        result = route_case(row)
        result["expected_decision"] = row["expected_decision"]
        result["match"] = result["decision"] == row["expected_decision"]
        results.append(result)
    out = base / args.output
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["case_id", "expected_decision", "decision", "status", "match", "reason"])
        writer.writeheader()
        for result in results:
            writer.writerow({key: result[key] for key in writer.fieldnames})
    print(f"Processed {len(results)} cases; {sum(r['match'] for r in results)} matched expected decisions.")
    print(f"Output: {out.relative_to(base)}")

if __name__ == "__main__":
    main()
