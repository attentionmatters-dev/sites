import sys
import tempfile
import unittest
import urllib.error
from datetime import datetime, timedelta, timezone
from email.message import Message
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))

import check_due

NOW = datetime(2026, 12, 27, 0, 30, tzinfo=timezone(timedelta(hours=1)))
BASE = "https://example.org/de/journal"


class DueTest(unittest.TestCase):
    def posts(self, files: dict[str, str]) -> list[str]:
        with tempfile.TemporaryDirectory() as folder:
            for name, front in files.items():
                path = Path(folder) / "example.org/content/de" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(
                    f"---\ntitle: x\n{front}\n---\n\npublishDate: 2020-01-01\n", "utf-8"
                )
            return [address for address, _ in check_due.due(Path(folder), NOW)]

    def test_only_posts_whose_date_has_passed(self) -> None:
        found = self.posts(
            {
                "journal/a-midnight.md": "publishDate: 2026-12-27T00:00:00+01:00",
                "journal/b-tomorrow.md": "publishDate: 2026-12-28T00:00:00+01:00",
                "journal/c-draft.md": "publishDate: 2026-12-01T00:00:00+01:00\ndraft: true",
                "journal/d-no-date.md": "date: 2026-12-01",
                "journal/e-day-only.md": "publishDate: 2026-12-26",
                "glossar/f.md": "publishDate: 2026-12-01",
            }
        )
        self.assertEqual(found, [f"{BASE}/a-midnight/", f"{BASE}/e-day-only/"])


class CheckTest(unittest.TestCase):
    def run_check(self, code: int, hours: int) -> tuple[bool, bool, list[str]]:
        return check_due.check([(f"{BASE}/a/", NOW - timedelta(hours=hours))], NOW, lambda _: code)

    def test_visible(self) -> None:
        self.assertEqual(self.run_check(200, 40), (False, False, []))

    def test_missing_then_overdue(self) -> None:
        self.assertEqual(self.run_check(404, 1), (True, False, []))
        self.assertEqual(self.run_check(404, 19), (True, True, []))

    def test_another_problem_is_not_a_missing_post(self) -> None:
        for code in (0, 503):
            missing, _, broken = self.run_check(code, 19)
            self.assertFalse(missing)
            self.assertEqual(len(broken), 1)


class StatusTest(unittest.TestCase):
    def status(self, answer: object) -> int:
        with mock.patch("check_due.urllib.request.urlopen", side_effect=[answer]):
            return check_due.status("https://example.org/")

    def test_answer_error_and_silence(self) -> None:
        response = mock.MagicMock()
        response.__enter__.return_value.status = 200
        self.assertEqual(self.status(response), 200)
        gone = urllib.error.HTTPError("https://example.org/", 404, "", Message(), None)
        self.assertEqual(self.status(gone), 404)
        self.assertEqual(self.status(TimeoutError()), 0)


if __name__ == "__main__":
    unittest.main()
