import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from relacoes_saudaveis.core import analyze, chart_svg, demo_steps, step_score
from relacoes_saudaveis.web import PAGE
from relacoes_saudaveis.server import PORT
from datetime import date

ROOT = os.path.join(os.path.dirname(__file__), "..")
KEYS = ["title", "subtitle", "warning", "horizon", "horizonhint", "progress",
        "donecount", "overdue", "duesoon", "nextstep", "areas", "steps",
        "stepshint", "try", "tryhint", "analyze", "limits", "communication",
        "trust", "quality_time", "boundaries", "repair", "gratitude",
        "priority", "effort", "due", "late", "score", "none", "ok", "err"]


class TestPlano(unittest.TestCase):
    def test_demo_weighted_progress(self):
        s = analyze(demo_steps())
        self.assertEqual(s["count"], 9)
        self.assertEqual(s["done_count"], 3)
        self.assertEqual(s["weighted_progress_pct"], 40.0)  # 14 of 35 priority weight
        self.assertEqual(s["date"], "2026-12-17")

    def test_overdue_and_next(self):
        s = analyze(demo_steps())
        self.assertEqual(s["overdue_count"], 2)
        self.assertEqual(s["overdue"][0], "Review the shared budget calmly")  # 7 days late
        self.assertEqual(s["next_step"]["title"], "Apologize and repair the missed plan")
        self.assertEqual(s["next_step"]["score"], 40.0)  # 5*10/2 + (14-(-1))
        self.assertTrue(s["next_step"]["overdue"])
        self.assertEqual(s["due_soon_count"], 3)

    def test_score_formula(self):
        ref = date(2026, 12, 17)
        step = {"title": "x", "area": "trust", "priority": 4, "effort": 2,
                "due": "2027-02-01", "done": False}
        self.assertEqual(step_score(step, ref), 20.0)  # no urgency far away
        step["due"] = "2026-12-17"
        self.assertEqual(step_score(step, ref), 34.0)  # +14 urgency

    def test_progress_by_area(self):
        s = analyze(demo_steps())
        self.assertEqual(s["by_area"]["communication"]["progress_pct"], 100.0)
        self.assertEqual(s["by_area"]["quality_time"]["progress_pct"], 57.1)
        self.assertEqual(s["by_area"]["trust"]["progress_pct"], 0.0)
        self.assertEqual(set(s["by_area"]), {"communication", "trust", "quality_time",
                                             "boundaries", "repair", "gratitude"})

    def test_all_done_has_no_next(self):
        steps = [dict(x, done=True) for x in demo_steps()]
        s = analyze(steps)
        self.assertEqual(s["weighted_progress_pct"], 100.0)
        self.assertIsNone(s["next_step"])
        self.assertEqual(s["overdue_count"], 0)

    def test_errors(self):
        with self.assertRaises(ValueError): analyze([])
        base = demo_steps()[0]
        for bad in [dict(base, area="money"), dict(base, priority=6),
                    dict(base, effort=0), dict(base, due="17/12/2026"),
                    dict(base, title=""), dict(base, done="yes")]:
            with self.assertRaises(ValueError): analyze([bad])
        with self.assertRaises(ValueError): analyze([base, dict(base)])  # duplicate

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_steps()), chart_svg(demo_steps()))
        self.assertIn("communication", chart_svg(demo_steps()))
        self.assertIn("40.0%", chart_svg(demo_steps()))

    def test_port(self):
        self.assertEqual(PORT, 11940)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1194-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       'localStorage.getItem("ara1194-lang")||"en"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        # same key set in the three dictionaries: each key exactly 3 times
        for key in KEYS:
            self.assertEqual(len(re.findall(r'(?<![A-Za-z_])' + key + r':"', PAGE)), 3, key)
        # explicit safety disclaimer in the three languages
        for needle in ["does not replace therapy", "não substitui terapia",
                       "no sustituye la terapia", "emergency services",
                       "serviços locais de emergência", "servicios locales de emergencia"]:
            self.assertIn(needle, PAGE)

    def test_readmes(self):
        checks = {"README.md": "does not replace therapy",
                  "README.pt-BR.md": "não substitui terapia",
                  "README.es.md": "no sustituye la terapia"}
        for f, disclaimer in checks.items():
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f)
            self.assertIn(disclaimer, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/passos.json"), encoding="utf-8") as fh:
            data = json.load(fh)
        s = analyze(data["steps"], data["reference_date"])
        self.assertEqual(s["weighted_progress_pct"], 40.0)
        self.assertEqual(s["count"], 9)


if __name__ == "__main__":
    unittest.main()
