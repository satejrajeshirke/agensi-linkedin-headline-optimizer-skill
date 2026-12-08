import unittest
from scripts.mod import optimize_headline
class T(unittest.TestCase):
    def test_opt(self): self.assertIn("AI Engineer | Python", optimize_headline("AI Engineer", ["Python", "FastAPI"]))
