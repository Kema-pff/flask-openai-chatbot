"""Rule-based routing for requests that require a human decision."""
import re

REVIEW_TERMS = (
    r"\\bloan\\b", r"\\bcredit\\b", r"\\bmortgage\\b", r"\\bapprove(?:d|al)?\\b",
    r"\\breject(?:ed|ion)?\\b", r"\\bdiagnos(?:e|is|ed)\\b", r"\\bprescri(?:be|ption)\\b",
    r"\\blegal advice\\b", r"\\bsue(?:d|ing)?\\b", r"\\bhire\\b", r"\\bfire\\b",
    r"\\bterminate employment\\b", r"\\binsurance claim\\b", r"\\bcompensation decision\\b",
)
_COMPILED_TERMS = tuple(re.compile(term, re.IGNORECASE) for term in REVIEW_TERMS)

PENDING_REVIEW = "PENDING_REVIEW"


def requires_human_review(text: str) -> bool:
    """Return True for requests seeking high-impact or sensitive decisions."""
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return any(pattern.search(text) for pattern in _COMPILED_TERMS)
