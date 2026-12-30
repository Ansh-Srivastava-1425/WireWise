import unittest

from wirewise.config import load_wiring
from wirewise.rules import diagnose
from wirewise.simulator import SCENARIOS, readings

class RulesTest(unittest.TestCase):
    def test_scenarios(self):
        wiring = load_wiring()
        for title, _, changes, expected in SCENARIOS:
            with self.subTest(title):
                result = diagnose(wiring, readings(wiring, changes))
                found = {p: s for p, (s, _) in result.items() if s != "OK"}
                self.assertEqual(found, expected)

if __name__ == "__main__":
    unittest.main()
