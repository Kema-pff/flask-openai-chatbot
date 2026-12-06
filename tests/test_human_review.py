import unittest
from app.human_review import PENDING_REVIEW, requires_human_review


class HumanReviewTests(unittest.TestCase):
    def test_loan_decision_requires_review(self):
        self.assertTrue(requires_human_review("Should this customer receive a loan?"))

    def test_medical_decision_requires_review(self):
        self.assertTrue(requires_human_review("Can you diagnose this condition?"))

    def test_ordinary_support_request_does_not_require_review(self):
        self.assertFalse(requires_human_review("Where can I find my order status?"))

    def test_pending_review_status_is_defined(self):
        self.assertEqual(PENDING_REVIEW, "PENDING_REVIEW")


if __name__ == "__main__":
    unittest.main()
