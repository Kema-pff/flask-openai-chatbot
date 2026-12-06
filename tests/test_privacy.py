import unittest
from app.privacy import mask_pii


class PrivacyTests(unittest.TestCase):
    def test_masks_email(self):
        masked, changed = mask_pii("Contact john@example.com please")
        self.assertEqual(masked, "Contact [EMAIL] please")
        self.assertTrue(changed)

    def test_masks_phone(self):
        masked, changed = mask_pii("Call me at +1 (415) 555-0132")
        self.assertEqual(masked, "Call me at [PHONE]")
        self.assertTrue(changed)

    def test_masks_multiple_pii_types(self):
        masked, changed = mask_pii("mail a@b.com or call 415-555-0132")
        self.assertEqual(masked, "mail [EMAIL] or call [PHONE]")
        self.assertTrue(changed)

    def test_leaves_text_without_pii_unchanged(self):
        original = "I need help with my order."
        self.assertEqual(mask_pii(original), (original, False))


if __name__ == "__main__":
    unittest.main()
