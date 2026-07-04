import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

REQUEST_LINE_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) (\S+) ')


def _expected():
    """Independently recompute total_requests, unique_ips, and the set of
    max-frequency paths straight from the raw log (never trusts the report
    or the solution code)."""
    paths, ips, total = Counter(), set(), 0
    for raw_line in LOG_PATH.read_text().splitlines():
        line = raw_line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = REQUEST_LINE_RE.search(line)
        if m:
            paths[m.group(1)] += 1
    top_count = max(paths.values())
    top_candidates = {p for p, c in paths.items() if c == top_count}
    return total, len(ips), top_candidates


def test_criterion_1_report_exists_and_is_valid_json_object():
    """instruction.md success criterion 1:
    /app/report.json exists and contains a single valid JSON object."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    text = REPORT_PATH.read_text()
    assert text.strip(), "/app/report.json is empty"
    data = json.loads(text)
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_criterion_2_required_keys_and_types():
    """instruction.md success criterion 2:
    The object contains total_requests, unique_ips, and top_path with the
    correct types (two integers and one string)."""
    data = json.loads(REPORT_PATH.read_text())
    required = {"total_requests", "unique_ips", "top_path"}
    missing = required - data.keys()
    assert not missing, f"report.json is missing keys: {missing}"
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"
    assert isinstance(data["top_path"], str), "top_path must be a string"


def test_criterion_3_total_requests_matches_log():
    """instruction.md success criterion 3:
    total_requests exactly matches the number of requests in
    /app/access.log."""
    data = json.loads(REPORT_PATH.read_text())
    total, _, _ = _expected()
    assert data["total_requests"] == total, (
        f"total_requests={data['total_requests']!r}, expected {total}"
    )


def test_criterion_4_unique_ips_matches_log():
    """instruction.md success criterion 4:
    unique_ips exactly matches the number of distinct client IPs in the
    log."""
    data = json.loads(REPORT_PATH.read_text())
    _, unique_ips, _ = _expected()
    assert data["unique_ips"] == unique_ips, (
        f"unique_ips={data['unique_ips']!r}, expected {unique_ips}"
    )


def test_criterion_5_top_path_matches_log():
    """instruction.md success criterion 5:
    top_path is one of the path(s) with the highest request count in the
    log."""
    data = json.loads(REPORT_PATH.read_text())
    _, _, top_candidates = _expected()
    assert data["top_path"] in top_candidates, (
        f"top_path={data['top_path']!r}, expected one of {sorted(top_candidates)}"
    )
