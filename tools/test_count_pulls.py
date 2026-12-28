import json
import tempfile
import unittest
from pathlib import Path
from typing import Any
from unittest import mock

import count_pulls


def pull(**changes: Any) -> dict[str, Any]:
    return {
        "merged_at": "2026-12-28T09:00:00Z",
        "user": {"type": "User"},
        "title": "feat: add a page",
    } | changes


class CountsTest(unittest.TestCase):
    def test_merged_pull_request_counts(self) -> None:
        self.assertTrue(count_pulls.counts(pull()))

    def test_deleted_account_counts(self) -> None:
        self.assertTrue(count_pulls.counts(pull(user=None)))

    def test_closed_bot_and_daily_figures_do_not_count(self) -> None:
        for other in (
            pull(merged_at=None),
            pull(user={"type": "Bot"}),
            pull(title="chore: update outcome figures"),
        ):
            self.assertFalse(count_pulls.counts(other))


class CountTest(unittest.TestCase):
    def test_reads_all_pages(self) -> None:
        pages = [[pull()] * 100, [pull(), pull(merged_at=None)]]
        with mock.patch("count_pulls.fetch", side_effect=pages) as fetch:
            self.assertEqual(count_pulls.count("sites", "t"), 101)
        self.assertEqual([call.args[1] for call in fetch.call_args_list], [1, 2])

    def test_fetch_reads_the_repository(self) -> None:
        body = mock.mock_open(read_data=json.dumps([pull()]).encode())
        with mock.patch("count_pulls.urllib.request.urlopen", body) as urlopen:
            self.assertEqual(count_pulls.fetch("sites", 2, "t"), [pull()])
        url = urlopen.call_args.args[0].full_url
        self.assertIn("/attentionmatters-dev/sites/pulls?state=closed", url)
        self.assertTrue(url.endswith("page=2"))


class MainTest(unittest.TestCase):
    def test_without_token(self) -> None:
        with mock.patch.dict("os.environ", {}, clear=True):
            self.assertEqual(count_pulls.main(), 2)

    def test_writes_the_sum(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "pulls.json"
            with (
                mock.patch.dict("os.environ", {"GH_TOKEN": "t"}),
                mock.patch("count_pulls.OUTPUT", output),
                mock.patch("count_pulls.count", return_value=3),
            ):
                self.assertEqual(count_pulls.main(), 0)
            self.assertEqual(json.loads(output.read_text()), {"merged": 15})


if __name__ == "__main__":
    unittest.main()
