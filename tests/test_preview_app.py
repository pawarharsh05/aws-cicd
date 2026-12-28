import unittest

from app import app


class PreviewAppTests(unittest.TestCase):
    def setUp(self) -> None:
        self.client = app.test_client()

    def test_homepage_is_served(self) -> None:
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.content_type)
        self.assertIn(b"<!DOCTYPE HTML", response.data[:200].upper())

    def test_css_asset_is_served(self) -> None:
        response = self.client.get("/css/styles.css")

        self.assertEqual(response.status_code, 200)
        self.assertIn("text/css", response.content_type)

    def test_javascript_asset_is_served(self) -> None:
        response = self.client.get("/js/script.js")

        self.assertEqual(response.status_code, 200)
        self.assertIn("javascript", response.content_type.lower())

    def test_missing_asset_returns_not_found(self) -> None:
        response = self.client.get("/js/does-not-exist.js")

        self.assertEqual(response.status_code, 404)

    def test_security_headers_are_present_on_successful_responses(self) -> None:
        response = self.client.get("/")

        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")
        self.assertEqual(
            response.headers["Referrer-Policy"],
            "strict-origin-when-cross-origin",
        )
        self.assertEqual(
            response.headers["Permissions-Policy"],
            "camera=(), geolocation=(), microphone=()",
        )

    def test_security_headers_are_present_on_error_responses(self) -> None:
        response = self.client.get("/missing")

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")


if __name__ == "__main__":
    unittest.main()
