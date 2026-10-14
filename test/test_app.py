import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "server"))

import app as forge  # noqa: E402


class StubTest(unittest.TestCase):
    def setUp(self):
        self.c = forge.app.test_client()

    def test_health_and_config(self):
        self.assertEqual(self.c.get("/api/health").get_json(), {"ok": True, "app": "stageforge", "stub": True})
        cfg = self.c.get("/api/stageforge/config").get_json()
        self.assertEqual(cfg["port"], 7444)
        self.assertTrue(cfg["routes"] and cfg["deps"] and cfg["risks"])

    def test_backlog_is_read_from_the_doc(self):
        sections = self.c.get("/api/backlog").get_json()
        self.assertTrue(any(s["section"] == "Next" and s["items"] for s in sections))

    def test_planned_routes_answer_501_not_404(self):
        for method, path in (("get", "/api/stages"), ("post", "/api/stages"), ("get", "/api/stages/x"), ("put", "/api/stages/x"),
                             ("delete", "/api/stages/x"), ("get", "/api/stages/x/export?camera=main")):
            self.assertEqual(getattr(self.c, method)(path).status_code, 501, (method, path))
        self.assertEqual(self.c.get("/api/nope").status_code, 404)

    def test_the_page_is_served_and_may_be_framed(self):
        r = self.c.get("/")
        self.assertEqual(r.status_code, 200)
        self.assertNotIn("X-Frame-Options", r.headers)


if __name__ == "__main__":
    unittest.main()
