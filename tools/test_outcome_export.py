import unittest
from datetime import UTC, datetime
from typing import Any
from unittest import mock

from outcome_export import QUERIES, build, query

NOW = datetime(2026, 12, 21, 5, 0, tzinfo=UTC)


def vector(value: float, **labels: str) -> dict[str, Any]:
    return {"metric": labels, "value": [0, str(value)]}


class BuildTest(unittest.TestCase):
    def test_figures_from_results(self) -> None:
        results = {
            "availability_30d": [
                vector(1, instance="https://attentionmatters.dev/"),
                vector(0.998, instance="https://wuffchat.de/"),
            ],
            "up_now": [
                vector(1, instance="https://attentionmatters.dev/"),
                vector(0, instance="https://wuffchat.de/"),
                vector(1, instance="https://app.wuffchat.de/healthz"),
            ],
            "availability_since": [vector(1797782400, instance="https://attentionmatters.dev/")],
            "rebuild_avg_seconds": [vector(3600)],
            "rebuild_count": [vector(1)],
            "rebuild_last": [vector(1796987520)],
            "deployment_avg30d_seconds": [vector(290)],
            "deployment_since": [vector(1797782400)],
            "critical_findings": [vector(0)],
            "scan_timestamp": [vector(NOW.timestamp() - 3600)],
            "quality_ratio": [vector(0.9206)],
            "quality_target_ratio": [vector(0.85)],
            "no_risky_advice": [vector(0)],
            "run_timestamp": [vector(NOW.timestamp() - 3600)],
            "run_success_ratio": [vector(0.98)],
            "precision_ratio": [vector(0.29)],
        }
        figures = build(results, NOW)
        self.assertEqual(figures["updated"], "2026-12-21")
        availability = figures["fruehlux"]["availability_30d_percent"]
        self.assertEqual(availability["overall"], 99.9)
        self.assertEqual(availability["measured_since"], "2026-12-20")
        self.assertEqual(figures["fruehlux"]["status"], "down")
        self.assertEqual(
            figures["fruehlux"]["rebuild"],
            {"average_minutes": 60, "count": 1, "last": "2026-12-11"},
        )
        self.assertEqual(
            figures["fruehlux"]["deployment"],
            {"average_30d_minutes": 5, "measured_since": "2026-12-20"},
        )
        self.assertEqual(figures["fruehlux"]["critical_findings"], 0)
        self.assertEqual(
            figures["wuffchat"],
            {
                "status": "up",
                "quality": {"percent": 92.1, "target_percent": 85.0},
                "safety_test_passed": False,
            },
        )
        self.assertEqual(
            figures["klarflux"],
            {"status": "up", "run_success_percent": 98, "precision_percent": 29},
        )

    def test_klarflux_is_down_after_a_missed_run(self) -> None:
        results: dict[str, list[dict[str, Any]]] = {name: [] for name in QUERIES}
        results["run_timestamp"] = [vector(NOW.timestamp() - 27 * 3600)]
        self.assertEqual(build(results, NOW)["klarflux"]["status"], "down")

    def test_klarflux_exports_only_status_and_two_percentages(self) -> None:
        figures = build({name: [] for name in QUERIES}, NOW)
        self.assertEqual(
            set(figures["klarflux"]), {"status", "run_success_percent", "precision_percent"}
        )

    def test_findings_of_an_old_scan_are_left_out(self) -> None:
        results: dict[str, list[dict[str, Any]]] = {name: [] for name in QUERIES}
        results["critical_findings"] = [vector(0)]
        results["scan_timestamp"] = [vector(NOW.timestamp() - 49 * 3600)]
        self.assertIsNone(build(results, NOW)["fruehlux"]["critical_findings"])

    def test_missing_series_give_none(self) -> None:
        figures = build({name: [] for name in QUERIES}, NOW)
        self.assertIsNone(figures["fruehlux"]["availability_30d_percent"]["overall"])
        self.assertIsNone(figures["fruehlux"]["rebuild"]["average_minutes"])
        self.assertIsNone(figures["fruehlux"]["status"])
        self.assertIsNone(figures["wuffchat"]["status"])
        self.assertIsNone(figures["wuffchat"]["quality"]["percent"])
        self.assertIsNone(figures["wuffchat"]["safety_test_passed"])
        self.assertIsNone(figures["klarflux"]["status"])


class QueryTest(unittest.TestCase):
    def query(self, body: str) -> list[dict[str, Any]]:
        with mock.patch(
            "outcome_export.urllib.request.urlopen", mock.mock_open(read_data=body.encode())
        ):
            return query("http://localhost", "up")

    def test_a_failed_query_is_an_error(self) -> None:
        self.assertEqual(self.query('{"status": "success", "data": {"result": []}}'), [])
        with self.assertRaises(RuntimeError):
            self.query('{"status": "error"}')


if __name__ == "__main__":
    unittest.main()
