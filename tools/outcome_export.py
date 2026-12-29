"""Export the public outcome figures from Prometheus to the site's data.

ADR-0034 in attentionmatters-dev/fruehlux.

Reads an allowlist of series from Prometheus on the owner's NAS, reached over
Tailscale (``PROMETHEUS_URL``), and writes
``sites/attentionmatters.dev/data/outcome.json``. Only the queries in
``QUERIES`` are read; every value is a number, never content. ``status`` is
the state at export time (every public address answers for fruehlux, the chat
for WuffChat); klarflux's status is "up" while the last run is at most 26 hours
old. Each application defines its figures in its own repository
(docs/outcome-kpis.md, klarflux docs/product/outcome-kpis.md). A figure without
data is null and is not shown; the scan findings are null once the scan is
older than 48 hours, so that an old zero is not taken for a new one.

Usage: ``PROMETHEUS_URL=http://<host>:9090 python3 tools/outcome_export.py``
"""

from __future__ import annotations

import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

OUTPUT = Path("sites/attentionmatters.dev/data/outcome.json")
WUFFCHAT_APP = "https://app.wuffchat.de/healthz"

# name -> (PromQL, label that splits the result or None for a single value)
QUERIES: dict[str, tuple[str, str | None]] = {
    "availability_30d": ('avg_over_time(probe_success{job="blackbox-https"}[30d])', "instance"),
    "up_now": ('probe_success{job="blackbox-https"}', "instance"),
    "availability_since": (
        'min_over_time(timestamp(probe_success{job="blackbox-https"})[30d:1h])',
        "instance",
    ),
    "rebuild_avg_seconds": ("outcome_fruehlux_rebuild_avg_seconds", None),
    "rebuild_count": ("outcome_fruehlux_rebuild_count", None),
    "rebuild_last": ("outcome_fruehlux_rebuild_last_timestamp_seconds", None),
    "deployment_avg30d_seconds": (
        'outcome_fruehlux_deployment_avg30d_seconds{app="all"}',
        None,
    ),
    "deployment_since": ("outcome_fruehlux_deployment_since_timestamp_seconds", None),
    "critical_findings": ("sum(outcome_fruehlux_critical_findings)", None),
    "scan_timestamp": ("min(outcome_fruehlux_scan_timestamp_seconds)", None),
    # WuffChat: weekly evaluation (dogbot docs/outcome-kpis.md).
    "quality_ratio": ("outcome_dogbot_quality_ratio", None),
    "quality_target_ratio": ("outcome_dogbot_quality_target_ratio", None),
    "no_risky_advice": ("outcome_dogbot_no_risky_advice", None),
    # Klarflux: daily run (klarflux docs/product/outcome-kpis.md).
    "run_timestamp": ("outcome_klarflux_run_timestamp_seconds", None),
    "run_success_ratio": ("outcome_klarflux_run_success_ratio", None),
    "precision_ratio": ("outcome_klarflux_precision_ratio", None),
}
RUN_FRESH_HOURS = 26
SCAN_FRESH_HOURS = 48


def query(base: str, promql: str) -> list[dict[str, Any]]:
    url = f"{base.rstrip('/')}/api/v1/query?{urllib.parse.urlencode({'query': promql})}"
    with urllib.request.urlopen(url, timeout=30) as response:
        body = json.load(response)
    if body.get("status") != "success":
        raise RuntimeError(f"query failed: {promql}")
    result: list[dict[str, Any]] = body["data"]["result"]
    return result


def single(result: list[dict[str, Any]]) -> float | None:
    return float(result[0]["value"][1]) if result else None


def by_label(result: list[dict[str, Any]], label: str) -> dict[str, float]:
    return {r["metric"].get(label, ""): float(r["value"][1]) for r in result}


def build(results: dict[str, list[dict[str, Any]]], now: datetime) -> dict[str, Any]:
    """Shape the raw query results into the published figures."""
    availability = by_label(results["availability_30d"], "instance")
    since = by_label(results["availability_since"], "instance")
    first = min(since.values(), default=None)
    up = by_label(results["up_now"], "instance")
    return {
        "updated": now.strftime("%Y-%m-%d"),
        "wuffchat": {
            "status": _status([up[WUFFCHAT_APP]] if WUFFCHAT_APP in up else []),
            "quality": {
                "percent": _percent(single(results["quality_ratio"])),
                "target_percent": _percent(single(results["quality_target_ratio"])),
            },
            "safety_test_passed": _check(single(results["no_risky_advice"])),
        },
        "klarflux": {
            "status": _fresh(single(results["run_timestamp"]), now),
            "run_success_percent": _whole_percent(single(results["run_success_ratio"])),
            "precision_percent": _whole_percent(single(results["precision_ratio"])),
        },
        "fruehlux": {
            "status": _status(list(up.values())),
            "availability_30d_percent": {
                "overall": round(100 * sum(availability.values()) / len(availability), 2)
                if availability
                else None,
                "measured_since": datetime.fromtimestamp(first, UTC).strftime("%Y-%m-%d")
                if first
                else None,
            },
            "rebuild": {
                "average_minutes": _minutes(single(results["rebuild_avg_seconds"])),
                "count": _int(single(results["rebuild_count"])),
                "last": _date(single(results["rebuild_last"])),
            },
            "deployment": {
                "average_30d_minutes": _minutes(single(results["deployment_avg30d_seconds"])),
                "measured_since": _date(single(results["deployment_since"])),
            },
            "critical_findings": _int(single(results["critical_findings"]))
            if _fresh(single(results["scan_timestamp"]), now, SCAN_FRESH_HOURS) == "up"
            else None,
        },
    }


def _status(values: list[float]) -> str | None:
    """ "up" if every probe succeeds at export time, "down" if one fails, None without data."""
    if not values:
        return None
    return "up" if all(v == 1 for v in values) else "down"


def _fresh(timestamp: float | None, now: datetime, hours: int = RUN_FRESH_HOURS) -> str | None:
    """ "up" if the last run is at most ``hours`` old, else "down"; None without data."""
    if timestamp is None:
        return None
    return "up" if now.timestamp() - timestamp <= hours * 3600 else "down"


def _percent(ratio: float | None) -> float | None:
    return round(100 * ratio, 1) if ratio is not None else None


def _whole_percent(ratio: float | None) -> int | None:
    return round(100 * ratio) if ratio is not None else None


def _date(timestamp: float | None) -> str | None:
    return datetime.fromtimestamp(timestamp, UTC).strftime("%Y-%m-%d") if timestamp else None


def _check(value: float | None) -> bool | None:
    """True if the check passed, False if it failed, None without data."""
    return value == 1 if value is not None else None


def _minutes(seconds: float | None) -> int | None:
    return round(seconds / 60) if seconds is not None else None


def _int(value: float | None) -> int | None:
    return int(value) if value is not None else None


def main() -> int:
    base = os.environ.get("PROMETHEUS_URL")
    if not base:
        print("PROMETHEUS_URL is not set", file=sys.stderr)
        return 2
    results = {name: query(base, promql) for name, (promql, _) in QUERIES.items()}
    figures = build(results, datetime.now(UTC))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(figures, indent=2, sort_keys=True) + "\n")
    print(f"wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
