"""PII detection and masking before data is sent to the language model."""
import re

EMAIL_PATTERN = re.compile(r"(?<![\w.+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}(?![\w.-])", re.IGNORECASE)
PHONE_PATTERN = re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{5,}\d)(?!\w)")


def mask_pii(text: str) -> tuple[str, bool]:
    """Replace email addresses and phone numbers; return (masked_text, changed)."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    masked = EMAIL_PATTERN.sub("[EMAIL]", text)

    def replace_phone(match: re.Match[str]) -> str:
        candidate = match.group(0)
        digits = re.sub(r"\\D", "", candidate)
        return "[PHONE]" if 7 <= len(digits) <= 15 else candidate

    masked = PHONE_PATTERN.sub(replace_phone, masked)
    return masked, masked != text
