#!/usr/bin/env python3
import argparse
import csv
from collections import defaultdict
from pathlib import Path

parser = argparse.ArgumentParser(description="Export planned article roadmap to Markdown.")
parser.add_argument("--data", default="data/planned-articles.csv")
parser.add_argument("--output", default="outputs/article-roadmap.md")
args = parser.parse_args()

with open(args.data, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

parts = defaultdict(list)
for row in rows:
    parts[row["part"]].append(row)

lines = ["# Article Roadmap", ""]
for part, items in parts.items():
    lines.append(f"## {part}")
    lines.append("")
    for row in sorted(items, key=lambda r: int(r["sequence"])):
        lines.append(f"- **{row['title']}** ({row['status']}) — {row['description']}")
    lines.append("")

Path(args.output).parent.mkdir(parents=True, exist_ok=True)
Path(args.output).write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote {args.output}")
