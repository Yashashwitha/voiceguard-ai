import argparse, json
from pathlib import Path
from .auditor import Auditor
from .io import load_calls
from .report import build_report

def run(input_path: str, output_path: str) -> dict:
    calls = load_calls(input_path)
    results = [Auditor().audit(call) for call in calls]
    report = build_report(results)
    Path(output_path).write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report

def main():
    parser = argparse.ArgumentParser(description="Audit voice-agent call transcripts")
    parser.add_argument("--input", default="data/sample_calls.json")
    parser.add_argument("--output", default="audit_report.json")
    args = parser.parse_args()
    report = run(args.input, args.output)
    print(json.dumps({k: v for k, v in report.items() if k != "results"}, indent=2))
    print(f"Full report written to {args.output}")

if __name__ == "__main__": main()
