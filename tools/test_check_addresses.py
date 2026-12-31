"""Tests for check_addresses.py with a simulated server."""

import tempfile
import unittest
from collections.abc import Sequence
from pathlib import Path

from check_addresses import MOVED, check, pages, read_moved

HOST = "example.dev"
INDEX = f"<sitemapindex><loc>https://{HOST}/de/sitemap.xml</loc></sitemapindex>"
SITE = {
    "/sitemap.xml": (200, "", INDEX),
    "/de/sitemap.xml": (200, "", f"<urlset><loc>https://{HOST}/de/a/</loc></urlset>"),
    "/de/a/": (200, "", ""),
    "/de/old/": (301, "/de/a/", ""),
}


def run(
    changes: dict[str, tuple[int, str, str]] | None = None,
    moved: Sequence[tuple[str, str]] = (),
    before: Sequence[str] = (),
) -> list[str]:
    site = {**SITE, **(changes or {})}
    return check(lambda path: site.get(path, (404, "", "")), HOST, list(moved), list(before))


class CheckAddressesTests(unittest.TestCase):
    def test_sound_site_passes(self) -> None:
        self.assertEqual(run(moved=[("/de/old/", "/de/a/")], before=["/de/a/", "/de/old/"]), [])

    def test_file_of_a_page_must_answer(self) -> None:
        page = {"/de/a/": (200, "", '<link href="/css/a.css?v=1"><img src=/images/b.webp>')}
        sheet = {"/css/a.css?v=1": (200, "", "")}
        redirected = {"/images/b.webp": (301, "/de/images/b.webp", "")}
        self.assertEqual(
            run({**page, **sheet, **redirected}),
            ["file /images/b.webp of a page: 301, expected 200 (see deploy/nginx.conf)"],
        )
        self.assertEqual(run({**page, **sheet, "/images/b.webp": (200, "", "")}), [])

    def test_removed_page_without_redirect_fails(self) -> None:
        self.assertIn("/de/gone/ is gone (404)", run(before=["/de/gone/"])[0])

    def test_page_removed_on_purpose(self) -> None:
        self.assertEqual(run(moved=[("/de/gone/", "-")], before=["/de/gone/"]), [])
        self.assertIn("expected 404", run(moved=[("/de/a/", "-")])[0])

    def test_temporary_redirect_is_not_enough(self) -> None:
        temporary = {"/de/old/": (302, "/de/a/", "")}
        self.assertEqual(len(run(temporary, moved=[("/de/old/", "/de/a/")])), 1)
        self.assertEqual(len(run(temporary, before=["/de/old/"])), 1)

    def test_redirect_chain_fails(self) -> None:
        chain = {"/de/older/": (301, "/de/old/", "")}
        self.assertEqual(len(run(chain, moved=[("/de/older/", "/de/old/")])), 1)
        self.assertEqual(len(run(chain, before=["/de/older/"])), 1)

    def test_wrong_target_fails(self) -> None:
        self.assertIn("expected 301 /de/b/", run(moved=[("/de/old/", "/de/b/")])[0])

    def test_sitemap_must_list_working_addresses(self) -> None:
        self.assertEqual(
            run({"/de/a/": (302, "/x/", "")}), ["sitemap address /de/a/: 302, expected 200"]
        )
        self.assertEqual(len(run({"/sitemap.xml": (404, "", "")})), 1)

    def test_pages_of_a_build(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("index.html", "de/a/index.html"):
                path = Path(tmp) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            self.assertEqual(pages(Path(tmp)), ["/", "/de/a/"])

    def test_list_of_moved_addresses_is_well_formed(self) -> None:
        moved = read_moved(MOVED.read_text("utf-8"))
        old = [path for path, _ in moved]
        self.assertEqual(len(old), len(set(old)))
        paths = [path for pair in moved for path in pair if path != "-"]
        self.assertTrue(all(path.startswith("/") and path.endswith("/") for path in paths))


if __name__ == "__main__":
    unittest.main()
