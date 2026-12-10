import unittest
from datetime import date
from opportunitylens.engine import evaluate, normalise_skills

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.profile = {"education":"undergraduate","skills":["Python","SQL","Excel"]}

    def test_skill_matching_case_insensitive(self):
        result = evaluate(self.profile, {"id":"T1","title":"Test","provider":"Demo",
            "required_skills":"python,sql","minimum_education":"undergraduate",
            "deadline":"2027-12-31","official_url":"https://example.org"}, today=date(2026,12,10))
        self.assertEqual(result.score, 100.0)
        self.assertEqual(result.matched_skills, ["python","sql"])
        self.assertTrue(result.eligible)

    def test_missing_skills_explained(self):
        result = evaluate(self.profile, {"id":"T2","title":"Test","provider":"Demo",
            "required_skills":"python,statistics","minimum_education":"undergraduate",
            "deadline":"2027-12-31","official_url":"https://example.org"}, today=date(2026,12,10))
        self.assertEqual(result.missing_skills, ["statistics"])
        self.assertEqual(result.score, 50.0)

    def test_expired_deadline(self):
        result = evaluate(self.profile, {"id":"T3","title":"Old","provider":"Demo",
            "required_skills":"python","minimum_education":"undergraduate",
            "deadline":"2026-01-01","official_url":"https://example.org"}, today=date(2026,12,10))
        self.assertFalse(result.eligible)

    def test_data_quality_flags(self):
        result = evaluate(self.profile, {"id":"T4","required_skills":""}, today=date(2026,12,10))
        self.assertIn("missing_official_url", result.flags)
        self.assertIn("missing_deadline", result.flags)
        self.assertIn("missing_required_skills", result.flags)

    def test_normalise_skills(self):
        self.assertEqual(normalise_skills(" Python,SQL; Excel "), {"python","sql","excel"})

if __name__ == "__main__":
    unittest.main()
