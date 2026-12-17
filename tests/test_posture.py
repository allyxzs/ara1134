import json, os, re, sys, threading, unittest, urllib.request
from http.server import HTTPServer
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from posture_plan.core import build_plan, chart_svg, demo_input, demo_plan, progression_rate
from posture_plan.server import Handler
from posture_plan.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def plan(**kw):
    base = dict(demo_input())
    base.update(kw)
    return build_plan(base)


class TestCore(unittest.TestCase):
    def test_demo_ramp(self):
        p = demo_plan()
        self.assertEqual(p["status"], "progress")
        self.assertEqual([w["minutes_per_session"] for w in p["weeks"]],
                         [10, 11, 12.1, 13.3, 14.6, 16.1, 17.7, 18])
        self.assertEqual(p["goal_reached_week"], 8)
        self.assertEqual(p["weeks"][0]["weekly_total_minutes"], 40)
        self.assertEqual(p["final_minutes"], 18)

    def test_never_exceeds_cap_or_goal(self):
        for pain, cap in [(0, 1.10), (3, 1.10), (5, 1.05)]:
            p = plan(pain_level=pain, goal_minutes=60, weeks=20)
            mins = [w["minutes_per_session"] for w in p["weeks"]]
            for a, b in zip(mins, mins[1:]):
                self.assertLessEqual(b, round(a * cap, 1) + 1e-9)
                self.assertLessEqual(b, 60)

    def test_high_pain_holds(self):
        p = plan(pain_level=8)
        self.assertEqual(p["status"], "hold")
        self.assertTrue(all(w["minutes_per_session"] == 10 for w in p["weeks"]))
        self.assertIn("see_professional", p["warnings"])
        self.assertIn("high_pain", p["warnings"])

    def test_warning_sign_holds(self):
        p = plan(pain_level=1, warning_sign=True)
        self.assertEqual(p["status"], "hold")
        self.assertEqual(p["max_weekly_increase_pct"], 0)
        self.assertIn("warning_sign", p["warnings"])
        self.assertIn("see_professional", p["warnings"])

    def test_moderate_pain_cautious(self):
        p = plan(pain_level=5)
        self.assertEqual(p["status"], "cautious")
        self.assertEqual(p["max_weekly_increase_pct"], 5)
        self.assertEqual(p["weeks"][1]["minutes_per_session"], 10.5)
        self.assertIn("caution_slow", p["warnings"])

    def test_progression_rate(self):
        self.assertEqual(progression_rate(3, False), 0.10)
        self.assertEqual(progression_rate(4, False), 0.05)
        self.assertEqual(progression_rate(7, False), 0.0)
        self.assertEqual(progression_rate(0, True), 0.0)

    def test_exercise_rotation_by_focus(self):
        for focus in ["neck", "back", "hips", "general"]:
            p = plan(focus=focus)
            for w in p["weeks"]:
                self.assertEqual(len(w["exercises"]), 3)
                self.assertEqual(len(set(w["exercises"])), 3)
        self.assertNotEqual(plan(focus="neck")["weeks"][0]["exercises"],
                            plan(focus="hips")["weeks"][0]["exercises"])

    def test_goal_not_reached_extra_weeks(self):
        p = plan(goal_minutes=30, weeks=4)
        self.assertIsNone(p["goal_reached_week"])
        self.assertGreater(p["extra_weeks_to_goal"], 0)
        self.assertIn("goal_not_reached", p["warnings"])

    def test_errors(self):
        for bad in [dict(focus="elbow"), dict(pain_level=11), dict(weeks=0),
                    dict(sessions_per_week=9), dict(goal_minutes=5),
                    dict(current_minutes=0)]:
            with self.assertRaises(ValueError):
                plan(**bad)
        with self.assertRaises(ValueError):
            build_plan("nope")

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_input()), chart_svg(demo_input()))
        self.assertIn("W8", chart_svg(demo_input()))

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/plano.json"), encoding="utf-8") as fh:
            p = build_plan(json.load(fh))
        self.assertEqual(p["final_minutes"], 18)


class TestServerAndI18n(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.srv.server_address[1]
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode()

    def test_health_demo_page(self):
        _, body = self.get("/api/health")
        self.assertEqual(json.loads(body),
                         {"ok": True, "agente": "ara1134", "porta": 11340})
        _, body = self.get("/api/demo")
        self.assertEqual(json.loads(body)["agent"], "ara1134")
        _, body = self.get("/")
        self.assertIn("Posture Plan", body)

    def test_post_plan_and_error(self):
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/plan",
            data=json.dumps(dict(demo_input(), pain_level=9)).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["status"], "hold")
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/plan",
            data=b'{"focus":"x"}',
            headers={"Content-Type": "application/json"}, method="POST")
        with self.assertRaises(urllib.error.HTTPError) as cm:
            urllib.request.urlopen(req)
        self.assertEqual(cm.exception.code, 400)

    def test_trilingual_page_keys_equal(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1134-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        sections = {}
        for lang, nxt in [("en", "\npt:{"), ("pt", "\nes:{"), ("es", "};")]:
            start = PAGE.index(lang + ":{") + len(lang) + 2
            end = PAGE.index(nxt, start)
            sections[lang] = set(re.findall(
                r'(?<=[{,])([A-Za-z_][A-Za-z0-9_]*):"', PAGE[start:end]))
        self.assertGreater(len(sections["en"]), 40)
        self.assertEqual(sections["en"], sections["pt"])
        self.assertEqual(sections["en"], sections["es"])

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "11340"]:
                self.assertIn(link, txt, f)


if __name__ == "__main__":
    unittest.main()
