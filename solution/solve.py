import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[0-9.]+"')

ips = set()
paths = Counter()
total = 0

with LOG_PATH.open(encoding="utf-8") as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line:
            continue
        total += 1
        parts = line.split()
        if parts:
            ips.add(parts[0])
        match = REQUEST_RE.search(line)
        if match:
            paths[match.group(1)] += 1

if paths:
    max_count = max(paths.values())
    top_path = min(path for path, count in paths.items() if count == max_count)
else:
    top_path = None

report = {
    "total_requests": total,
    "unique_ips": len(ips),
    "client_ips": sorted(ips),
    "path_counts": dict(sorted(paths.items())),
    "top_path": top_path,
}

REPORT_PATH.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
