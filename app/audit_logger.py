"""Privacy-conscious JSON Lines audit logging for governance events."""
import json
import logging
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ALLOWED_EVENTS = {
    "USER_REQUEST_RECEIVED",
    "PII_MASKING_TRIGGERED",
    "HUMAN_REVIEW_REQUESTED",
    "AI_RESPONSE_GENERATED",
    "GOVERNANCE_CONTROL_TRIGGERED",
    "AI_REQUEST_FAILED",
}


def write_audit_event(event_type: str, *, details: dict[str, Any] | None = None, log_path: str | None = None) -> dict[str, Any]:
    """Append a timestamped event. Callers must pass metadata, never raw prompts or secrets."""
    if event_type not in ALLOWED_EVENTS:
        raise ValueError(f"Unsupported audit event: {event_type}")
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "details": details or {},
    }
    destination = Path(log_path or os.getenv("AUDIT_LOG_PATH", "logs/audit.log"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("a", encoding="utf-8") as audit_file:
        audit_file.write(json.dumps(record, ensure_ascii=False, default=str) + "\\n")
    return record
