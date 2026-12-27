import glob, os, sys, unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
import margin_calculator

def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

class TestSellThroughAudits(unittest.TestCase):
    def test_01_root_landing_has_three_step_ladder(self):
        html = read_text(os.path.join(REPO, "index.html"))
        self.assertIn("Free 3-Listing Audit", html)
        self.assertIn("One-Time Store Rescue", html)
        self.assertIn("Monthly Catalog Care", html)
        self.assertIn("$299", html)

    def test_02_all_40_audits_exist(self):
        audits = glob.glob(os.path.join(REPO, "audits", "*", "index.html"))
        self.assertEqual(len(audits), 40)

    def test_03_all_40_audits_have_retainer_card(self):
        for p in glob.glob(os.path.join(REPO, "audits", "*", "index.html")):
            txt = read_text(p)
            self.assertIn("sellthrough-retainer-card", txt, p)
            self.assertIn("Monthly Catalog Care Retainer", txt, p)

    def test_04_all_40_audits_have_hidden_loom_slot(self):
        for p in glob.glob(os.path.join(REPO, "audits", "*", "index.html")):
            txt = read_text(p)
            self.assertIn('class="loom-slot"', txt, p)
            self.assertIn('data-loom-url="" hidden', txt, p)

    def test_05_all_40_audits_preserve_csvB64_and_stripe_counts(self):
        live_count = 0
        test_count = 0
        for p in glob.glob(os.path.join(REPO, "audits", "*", "index.html")):
            txt = read_text(p)
            self.assertIn("var csvB64 =", txt, p)
            if "https://buy.stripe.com/5kQ28t7Q6bsW4ka3wB8AE02" in txt:
                live_count += 1
            if "https://buy.stripe.com/test_live_ready" in txt:
                test_count += 1
        self.assertEqual(live_count, 34)
        self.assertEqual(test_count, 5)

    def test_06_no_duplicate_retainer_markers(self):
        for p in glob.glob(os.path.join(REPO, "audits", "*", "index.html")):
            txt = read_text(p)
            self.assertEqual(txt.count("sellthrough-retainer-v1"), 1, p)

    def test_07_margin_calculator_above_80_percent(self):
        for tier, cfg in margin_calculator.TIERS.items():
            res = margin_calculator.compute_margin(cfg["price"], cfg["est_api_cost"])
            self.assertTrue(res["meets_80_pct_floor"], f"{tier} below 80%: {res}")

    def test_08_outreach_guide_has_no_em_dash(self):
        txt = read_text(os.path.join(REPO, "outreach", "EBAY_ADVICE_OUTREACH.md"))
        self.assertNotIn("—", txt)
        self.assertIn("Monthly Catalog Care", txt)

if __name__ == "__main__":
    unittest.main()
