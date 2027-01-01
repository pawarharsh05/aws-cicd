from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.validate_site import validate_site


class ValidateSiteTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def write(self, relative_path: str, content: str) -> None:
        target = self.root / relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def test_valid_local_assets_and_external_links_pass(self) -> None:
        self.write("index.html", """
            <html>
              <head><link rel="stylesheet" href="css/site.css"></head>
              <body>
                <img src="images/avatar.png">
                <a href="https://example.com">External</a>
                <a href="#contact">Section</a>
                <a href="mailto:hello@example.com">Email</a>
              </body>
            </html>
        """)
        self.write("css/site.css", "body { margin: 0; }")
        self.write("images/avatar.png", "test fixture")

        self.assertEqual(validate_site(self.root), [])

    def test_missing_local_asset_is_reported(self) -> None:
        self.write("index.html", '<script src="js/missing.js"></script>')

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("missing local src", issues[0])
        self.assertIn("js/missing.js", issues[0])

    def test_parent_directory_reference_is_rejected(self) -> None:
        self.write("index.html", '<a href="../outside.html">Outside</a>')

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("escapes the site root", issues[0])

    def test_directory_reference_uses_index_html(self) -> None:
        self.write("index.html", '<a href="docs/">Docs</a>')
        self.write("docs/index.html", "<h1>Docs</h1>")

        self.assertEqual(validate_site(self.root), [])

    def test_missing_root_html_is_reported(self) -> None:
        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("No root-level HTML files", issues[0])

    def test_root_relative_asset_reference_uses_site_root(self) -> None:
        self.write("index.html", '<link rel="stylesheet" href="/css/site.css">')
        self.write("css/site.css", "body { color: black; }")

        self.assertEqual(validate_site(self.root), [])

    def test_url_encoded_local_asset_path_is_resolved(self) -> None:
        self.write("index.html", '<img src="images/avatar%20one.png">')
        self.write("images/avatar one.png", "test fixture")

        self.assertEqual(validate_site(self.root), [])

    def test_missing_directory_index_is_reported(self) -> None:
        self.write("index.html", '<a href="docs/">Docs</a>')
        (self.root / "docs").mkdir()

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("missing local href", issues[0])

    def test_symlink_that_targets_outside_site_root_is_rejected(self) -> None:
        with TemporaryDirectory() as outside_dir:
            outside_file = Path(outside_dir) / "outside.html"
            outside_file.write_text("<h1>Outside</h1>", encoding="utf-8")
            (self.root / "linked.html").symlink_to(outside_file)
            self.write("index.html", '<a href="linked.html">Linked page</a>')

            issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("escapes the site root", issues[0])

    def test_protocol_relative_external_url_is_ignored(self) -> None:
        self.write("index.html", '<a href="//example.com/docs">External</a>')

        self.assertEqual(validate_site(self.root), [])

    def test_query_and_fragment_do_not_change_local_asset_lookup(self) -> None:
        self.write("index.html", '<script src="js/app.js?v=2#init"></script>')
        self.write("js/app.js", "console.log('ready');")

        self.assertEqual(validate_site(self.root), [])

    def test_each_root_html_document_is_validated(self) -> None:
        self.write("index.html", '<link href="css/missing.css" rel="stylesheet">')
        self.write("about.html", '<script src="js/missing.js"></script>')

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 2)
        self.assertTrue(any("index.html" in issue for issue in issues))
        self.assertTrue(any("about.html" in issue for issue in issues))

    def test_encoded_parent_directory_traversal_is_rejected(self) -> None:
        self.write("index.html", '<a href="%2e%2e/outside.html">Outside</a>')

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("escapes the site root", issues[0])

    def test_all_local_srcset_candidates_are_validated(self) -> None:
        self.write(
            "index.html",
            '<img srcset="images/small.png 1x, images/large.png 2x">',
        )
        self.write("images/small.png", "small image")

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("missing local srcset", issues[0])
        self.assertIn("images/large.png", issues[0])

    def test_data_url_in_srcset_is_ignored_and_local_candidate_is_checked(self) -> None:
        self.write(
            "index.html",
            '<img srcset="data:image/svg+xml,%3Csvg%3E 1x, images/large.png 2x">',
        )
        self.write("images/large.png", "large image")

        self.assertEqual(validate_site(self.root), [])

    def test_srcset_parent_directory_reference_is_rejected(self) -> None:
        self.write("index.html", '<img srcset="../outside.png 2x">')

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("srcset escapes the site root", issues[0])


    def test_video_poster_asset_is_validated(self) -> None:
        self.write("index.html", '<video poster="media/preview.jpg"></video>')
        self.write("media/preview.jpg", "poster fixture")

        self.assertEqual(validate_site(self.root), [])

    def test_missing_video_poster_is_reported(self) -> None:
        self.write("index.html", '<video poster="media/missing.jpg"></video>')

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("missing local poster", issues[0])

    def test_object_data_asset_is_validated(self) -> None:
        self.write("index.html", '<object data="media/diagram.svg"></object>')
        self.write("media/diagram.svg", "<svg></svg>")

        self.assertEqual(validate_site(self.root), [])

    def test_missing_object_data_asset_is_reported(self) -> None:
        self.write("index.html", '<object data="media/missing.svg"></object>')

        issues = validate_site(self.root)

        self.assertEqual(len(issues), 1)
        self.assertIn("missing local data", issues[0])

    def test_external_video_poster_is_ignored(self) -> None:
        self.write("index.html", '<video poster="https://cdn.example.com/preview.jpg"></video>')

        self.assertEqual(validate_site(self.root), [])


if __name__ == "__main__":
    unittest.main()
