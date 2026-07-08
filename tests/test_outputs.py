import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[0-9.]+"')
REQUIRED_KEYS = {"total_requests", "unique_ips", "client_ips", "path_counts", "top_path"}


def expected_report():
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
            assert parts, f"malformed log line: {line!r}"
            ips.add(parts[0])
            match = REQUEST_RE.search(line)
            assert match, f"could not parse request path from: {line!r}"
            paths[match.group(1)] += 1

    max_count = max(paths.values()) if paths else 0
    top_path = min((p for p, c in paths.items() if c == max_count), default=None)

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "client_ips": sorted(ips),
        "path_counts": dict(sorted(paths.items())),
        "top_path": top_path,
    }


def load_report():
    assert REPORT_PATH.exists(), "expected /app/report.json to exist"
    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError(f"/app/report.json is not valid JSON: {exc}") from exc


def test_report_schema_is_exact():
    report = load_report()
    assert set(report) == REQUIRED_KEYS
    assert isinstance(report["total_requests"], int)
    assert isinstance(report["unique_ips"], int)
    assert isinstance(report["client_ips"], list)
    assert isinstance(report["path_counts"], dict)
    assert report["top_path"] is None or isinstance(report["top_path"], str)


def test_report_matches_access_log():
    assert load_report() == expected_report()
