import importlib.util
import io
import json
import os
import re
import unittest
from contextlib import redirect_stdout

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, rel))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


em = load("skills/expected-move/em.py", "em")
size = load("skills/0dte-checklist/size.py", "size")


def run(mod, args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        mod.main(args + ["--json"])
    return json.loads(buf.getvalue())


class ExpectedMoveTest(unittest.TestCase):
    def test_matches_the_learn_article_example(self):
        # dugrilab.com/learn/expected-move: 6,000 x 0.16 x sqrt(1/365) ~ 50
        self.assertAlmostEqual(em.move_from_iv(6000, 16, 1), 50.25, places=1)
        self.assertAlmostEqual(em.move_from_iv(6000, 16, 7), 133.0, delta=0.5)

    def test_square_root_of_time(self):
        self.assertAlmostEqual(em.move_from_iv(100, 20, 4) / em.move_from_iv(100, 20, 1), 2.0)

    def test_straddle(self):
        self.assertAlmostEqual(em.move_from_straddle(40), 50.0)

    def test_hours_left_use_trading_day_basis(self):
        r = run(em, ["--price", "6000", "--vix", "16", "--hours", "6.5"])
        one = [b for b in r["bands"] if b["sd"] == 1.0][0]
        self.assertAlmostEqual(one["move"], 6000 * 0.16 / 252 ** 0.5, places=1)

    def test_bands_are_symmetric(self):
        for b in run(em, ["--price", "500", "--iv", "20", "--days", "3"])["bands"]:
            self.assertAlmostEqual(500 - b["low"], b["high"] - 500, places=1)

    def test_rejects_nonsense(self):
        for bad in [(0, 16, 1), (100, 0, 1), (100, 16, 0)]:
            with self.assertRaises(ValueError):
                em.move_from_iv(*bad)
        with self.assertRaises(ValueError):
            em.days_from_hours(7)


class SizeTest(unittest.TestCase):
    def test_basic(self):
        r = size.contracts(25000, 1, 180)
        self.assertEqual(r["contracts"], 1)
        self.assertLessEqual(r["risk_if_wrong"], 250)

    def test_spread_max_loss(self):
        self.assertAlmostEqual(size.spread_max_loss(5, 1.10), 390.0)
        with self.assertRaises(ValueError):
            size.spread_max_loss(5, 5)

    def test_daily_limit_caps_size(self):
        r = size.contracts(100000, 1, 100, daily_limit=750, lost_today=500)
        self.assertEqual(r["contracts"], 2)
        self.assertFalse(r["stop_for_today"])

    def test_stop_when_one_loss_breaks_the_day(self):
        r = size.contracts(25000, 2, 390, daily_limit=750, lost_today=400)
        self.assertTrue(r["stop_for_today"])
        self.assertEqual(r["contracts"], 0)

    def test_never_rounds_up(self):
        self.assertEqual(size.contracts(10000, 1, 99.99)["contracts"], 1)
        self.assertEqual(size.contracts(10000, 1, 100.01)["contracts"], 0)


class SkillFilesTest(unittest.TestCase):
    NAMES = ("expected-move", "day-plan", "0dte-checklist")

    def test_each_skill_has_frontmatter(self):
        for n in self.NAMES:
            with open(os.path.join(ROOT, "skills", n, "SKILL.md"), encoding="utf-8") as f:
                t = f.read()
            m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", t)
            self.assertTrue(m, n)
            self.assertEqual(m.group(1), n)
            self.assertLessEqual(len(m.group(2)), 1024, n)

    def test_no_promises(self):
        banned = ("win rate of", "guaranteed", "high-probability setup", "will bounce", "sure thing")
        for n in self.NAMES:
            with open(os.path.join(ROOT, "skills", n, "SKILL.md"), encoding="utf-8") as f:
                t = f.read().lower()
            for b in banned:
                self.assertNotIn(b, t, (n, b))

    def test_scripts_do_not_touch_the_network(self):
        for rel in ("skills/expected-move/em.py", "skills/0dte-checklist/size.py"):
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                t = f.read()
            for mod in ("urllib", "requests", "http.client", "socket"):
                self.assertNotIn(mod, t, (rel, mod))


if __name__ == "__main__":
    unittest.main()
