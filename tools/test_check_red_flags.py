import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from check_red_flags import find, is_checked, main, new_lines, parse_terms

PAGE = "sites/a/content/de/journal/x.md"


class RedFlagTests(unittest.TestCase):
    def test_parse_with_and_without_category(self) -> None:
        terms = parse_terms("# comment\n3: Budget\nGeheimwort\n\n")
        self.assertEqual(terms, [("3", "Budget"), ("?", "Geheimwort")])

    def test_find_whole_words_case_insensitive(self) -> None:
        terms = [("2", "Keller")]
        self.assertEqual(find("Im keller.\nKellerfenster\n", terms), [(1, "2")])

    def test_only_german_content_and_the_inventory_are_checked(self) -> None:
        self.assertTrue(is_checked("editorial/inventory.toml"))
        self.assertTrue(is_checked("sites/a/content/de/journal/x.md"))
        self.assertFalse(is_checked("sites/a/content/en/journal/x.md"))
        self.assertFalse(is_checked("docs/notes.md"))
        self.assertFalse(is_checked("sites/a/data/outcome.json"))

    def test_only_new_wording_counts(self) -> None:
        before = "Im Keller.\nAlt.\n"
        linked = 'Im {{< g "k" >}}Keller{{< /g >}}.\nAlt.\nNeu im Keller.\n'
        self.assertEqual(new_lines(linked, before), {3})
        self.assertEqual(new_lines("Im Keller und Dach.\n", before), {1})
        self.assertEqual(new_lines("Im Keller.\n", ""), {1})


class PullRequestTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)
        self.git("init", "-q")
        self.base = self.commit("Im Keller.\n")

    def git(self, *args: str) -> str:
        name = ["-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false"]
        return subprocess.run(
            ["git", *name, *args], check=True, capture_output=True, text=True
        ).stdout.strip()

    def commit(self, text: str, path: str = PAGE) -> str:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(text, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-qm", "x")
        return self.git("rev-parse", "HEAD")

    def check(self, **labels: str) -> int:
        env = {"SITES_RED_FLAGS": "2: Keller", "RED_FLAGS_REQUIRED": "true", **labels}
        with mock.patch.dict(os.environ, env):
            return main(["check", self.base])

    def test_a_link_in_an_old_line_passes(self) -> None:
        self.commit('Im {{< g "k" >}}Keller{{< /g >}}.\n')
        self.assertEqual(self.check(), 0)

    def test_a_new_line_and_a_new_file_wait_for_the_owner(self) -> None:
        self.commit("Im Keller.\nNoch ein Keller.\n")
        self.assertEqual(self.check(), 1)
        self.assertEqual(self.check(RED_FLAG_OK="true"), 0)
        self.commit("Im Keller.\n")
        self.commit("Im Keller.\n", "sites/a/content/de/journal/y.md")
        self.assertEqual(self.check(), 1)

    def test_owner_review_holds_without_a_finding(self) -> None:
        self.commit("Im Keller.\nHarmlos.\n")
        self.assertEqual(self.check(), 0)
        self.assertEqual(self.check(OWNER_REVIEW="true"), 1)
        self.assertEqual(self.check(OWNER_REVIEW="true", RED_FLAG_OK="true"), 0)


if __name__ == "__main__":
    unittest.main()
