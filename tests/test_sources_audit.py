import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audits.sources import observe, render_review


class RenderTest(unittest.TestCase):
    def test_empty_when_all_ok(self):
        cur = {"https://a.gov.vn/": {"status": 200}, "https://b/": {"status": "skipped"},
               "https://c/": {"status": 403}, "https://d/": {"status": 301}}
        self.assertEqual(render_review(cur, {u: {"x"} for u in cur}), "")

    def test_lists_failures_with_source_ids(self):
        cur = {"https://a.gov.vn/": {"status": 200}, "https://b.gov.vn/x": {"status": 404}, "https://c.gov.vn/": {"status": "URLError"}}
        ids = {"https://a.gov.vn/": {"s1"}, "https://b.gov.vn/x": {"s3", "s2"}, "https://c.gov.vn/": {"s4"}}
        body = render_review(cur, ids)
        self.assertIn("2 trên 3 URL", body)
        self.assertIn("| https://b.gov.vn/x | s2, s3 | 404 |", body)
        self.assertNotIn("https://a.gov.vn/", body)

    def test_truncates_long_list(self):
        cur = {f"https://x.gov.vn/{i}": {"status": 404} for i in range(130)}
        body = render_review(cur, {u: {"s"} for u in cur})
        self.assertIn("và 30 URL nữa", body)

    def test_url_with_space_is_reported_not_raised(self):
        public = [(0, 0, 0, "", ("93.184.216.34", 443))]  # không cần mạng
        with patch("audits.sources.socket.getaddrinfo", return_value=public):
            self.assertEqual(observe("https://example.com/a b.pdf")["status"], "InvalidURL")


if __name__ == "__main__":
    unittest.main()
