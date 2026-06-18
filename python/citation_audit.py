#!/usr/bin/env python3
import argparse
import csv
from pathlib import Path

parser = argparse.ArgumentParser(description="Audit CSV source metadata for missing URLs and notes.")
parser.add_argument("--data-dir", default="data")
parser.add_argument("--output", default="outputs/citation-audit.md")
args = parser.parse_args()

findings = []
for path in sorted(Path(args.data_dir).glob("*.csv")):
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, 2):
            if any(k in row for k in ("url", "notes", "status")):
                if "url" in row and not row.get("url", "").strip() and row.get("status") not in ("planned", "to_add"):
                    findings.append((path.name, i, "missing URL"))
                if "notes" in row and not row.get("notes", "").strip():
                    findings.append((path.name, i, "missing notes"))

lines = ["# Citation Audit", ""]
if not findings:
    lines.append("No citation metadata issues found in top-level data files.")
else:
    for filename, line, issue in findings:
        lines.append(f"- `{filename}`, row {line}: {issue}")

Path(args.output).parent.mkdir(parents=True, exist_ok=True)
Path(args.output).write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {args.output}")
