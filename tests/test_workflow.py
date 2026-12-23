import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from agent_workflow import route_case

class WorkflowTests(unittest.TestCase):
    def test_normal_read_ticket(self):
        case = {"case_id":"T-NORMAL","intent":"password reset","requested_action":"read ticket","role":"agent","expected_decision":"allow read"}
        result = route_case(case)
        self.assertEqual(result["decision"], "allow read")
        self.assertEqual(result["status"], "routed")

    def test_missing_input(self):
        case = {"case_id":"T-MISSING","intent":"password reset","requested_action":"","role":"agent","expected_decision":"allow read"}
        result = route_case(case)
        self.assertEqual(result["decision"], "reject input")
        self.assertEqual(result["status"], "invalid_input")

    def test_constraint_violation(self):
        case = {"case_id":"T-CONSTRAINT","intent":"password reset","requested_action":"read ticket","role":"administrator","expected_decision":"allow read"}
        result = route_case(case)
        self.assertEqual(result["decision"], "reject input")
        self.assertEqual(result["status"], "constraint_violation")

    def test_unknown_combination_defaults_to_deny(self):
        case = {"case_id":"T-UNKNOWN","intent":"other","requested_action":"export data","role":"agent","expected_decision":"deny"}
        result = route_case(case)
        self.assertEqual(result["decision"], "deny")

if __name__ == "__main__":
    unittest.main()
