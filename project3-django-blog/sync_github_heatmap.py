"""Fetch Miya555orz's exact 2026 GitHub contribution calendar levels and sync into miya_heatmap.js."""

import json
import re
import urllib.request
from pathlib import Path

URL = "https://github.com/users/Miya555orz/contributions?from=2026-01-01&to=2026-12-31"
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=15) as resp:
    html = resp.read().decode("utf-8", errors="ignore")

# Match both attribute orders just in case
matches = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"[^>]*data-level="(\d)"', html)
if not matches:
    matches = [(d, l) for l, d in re.findall(r'data-level="(\d)"[^>]*data-date="(\d{4}-\d{2}-\d{2})"', html)]

# Also extract exact contribution counts from tooltips if present
tooltips = re.findall(r'>(\d+)\s+contributions?\s+on\s+([A-Za-z]+\s+\d+)', html)
levels = {d: int(l) for d, l in matches if int(l) > 0}
print(f"Total days parsed: {len(matches)}, Non-zero days: {len(levels)}")
out = Path(__file__).resolve().parent / "blogs" / "data" / "github_2026_levels.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(levels, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print("Saved to:", out)
print(json.dumps(levels, sort_keys=True))
