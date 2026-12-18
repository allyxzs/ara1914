import json, os, sys, threading, unittest, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
from herb_planner.core import plan, DEMO
from herb_planner.grafico import grafico_svg
from herb_planner.web import PAGE
from herb_planner.server import make_server


class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = plan(DEMO)
        self.assertEqual(r["germination_days"], 7)
        self.assertEqual(r["days_to_harvest"], 35)
        self.assertEqual(r["harvest_month"], 11)   # sow Sep + 2 months
        self.assertEqual(r["water_ml_week"], 2800)
        self.assertEqual(r["sun_verdict"], "ideal")
        self.assertEqual(r["warnings"], [])

    def test_low_sun_stretches(self):
        r = plan({**DEMO, "sun_hours": 3})
        self.assertGreater(r["days_to_harvest"], 35)
        self.assertEqual(r["sun_verdict"], "too shady")
        self.assertIn("low_sun", r["warnings"])

    def test_herb_warnings(self):
        self.assertIn("mint_spreads", plan({**DEMO, "herb": "mint"})["warnings"])
        self.assertIn("cilantro_bolts", plan({**DEMO, "herb": "cilantro"})["warnings"])
        self.assertIn("slow_germination", plan({**DEMO, "herb": "parsley"})["warnings"])

    def test_validation(self):
        for bad in ({**DEMO, "herb": "oregano"}, {**DEMO, "pots": 0},
                    {**DEMO, "sun_hours": 20}, {**DEMO, "sow_month": 13}):
            with self.assertRaises(ValueError):
                plan(bad)


class PageTest(unittest.TestCase):
    def test_i18n_parity_and_selector(self):
        raw = PAGE.split("var I18N=", 1)[1].split(";\nvar FIELDS", 1)[0]
        i18n = json.loads(raw)
        self.assertEqual(set(i18n), {"en", "pt", "es"})
        keys = set(i18n["en"])
        self.assertEqual(keys, set(i18n["pt"]))
        self.assertEqual(keys, set(i18n["es"]))
        self.assertIn("localStorage", PAGE)
        for lab in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(lab, PAGE)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for other in ("README.md", "README.pt-BR.md", "README.es.md"):
                self.assertIn(other, text)

    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("<svg", grafico_svg())


class ServerTest(unittest.TestCase):
    def test_health_demo_and_post(self):
        httpd = make_server(0)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                health = json.load(r)
            self.assertEqual(health, {"ok": True, "agente": "ara1914", "porta": port})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r), plan(DEMO))
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/herbs",
                data=json.dumps(DEMO).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(json.load(r), plan(DEMO))
        finally:
            httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
