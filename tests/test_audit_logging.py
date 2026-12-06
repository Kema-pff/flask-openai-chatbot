import json
import tempfile
import unittest
from pathlib import Path
from app.audit_logger import write_audit_event


class AuditLoggingTests(unittest.TestCase):
    def test_records_timestamped_event_and_type(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "audit.log"
            record = write_audit_event("USER_REQUEST_RECEIVED", details={"request_id": "test-1"}, log_path=str(path))
            stored = json.loads(path.read_text(encoding="utf-8").strip())
            self.assertEqual(stored["event_type"], "USER_REQUEST_RECEIVED")
            self.assertEqual(stored["details"]["request_id"], "test-1")
            self.assertIn("timestamp", stored)
            self.assertEqual(record, stored)

    def test_rejects_unknown_event(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                write_audit_event("RAW_PROMPT", log_path=str(Path(directory) / "audit.log"))


if __name__ == "__main__":
    unittest.main()
