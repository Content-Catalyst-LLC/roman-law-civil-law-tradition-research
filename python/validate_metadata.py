#!/usr/bin/env python3
import json
import sys
from pathlib import Path

required = ["title", "slug", "repo", "article_map_url", "cluster_url", "series", "parent_pillar"]
paths = list(Path("articles").glob("*/metadata.json"))
errors = []
for path in paths:
    data = json.loads(path.read_text(encoding="utf-8"))
    for key in required:
        if not data.get(key):
            errors.append(f"{path}: missing {key}")

if errors:
    print("Metadata validation failed:")
    for err in errors:
        print("-", err)
    sys.exit(1)
print(f"Metadata validation passed for {len(paths)} file(s).")
