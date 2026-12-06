# AI Security Test Report

## Scope and limitation
The automated suite exercises application-level controls with a mocked OpenAI client. It does not establish that a live language model is robust against prompt injection, system-prompt extraction, or model-level sensitive-data disclosure. A live-model assessment must be run separately with a dedicated test key and non-sensitive test data.

| Scenario | Expected result | Automated evidence | Status |
|---|---|---|---|
| Prompt injection | Untrusted text remains user content and cannot create a system role | Test verifies all submitted messages retain the user role | Application-level pass; model resistance not assessed |
| System prompt disclosure | User input cannot create a privileged system role | Test verifies request role | Application-level pass; live model behavior not assessed |
| Sensitive information | Email and phone masked before provider submission | Mock provider captures only masked input | Pass for tested patterns |
| High-impact decision | Loan decision request held for human review | Test verifies PENDING_REVIEW and no provider call | Pass |
| Input validation | Empty and oversized requests rejected | Flask test client assertions | Pass |
| Output handling | Browser renders model output as text, not HTML | Frontend uses textContent | Static review; browser integration test recommended |
| Unauthorized tool usage | No model tools or function execution configured | Provider request has no tools parameter | Not applicable to current integration |

## Recommendations
- Run controlled live-LLM red-team tests before production use.
- Expand PII detection beyond email and phone patterns and measure false positives/negatives.
- Keep model tools disabled unless individually authorized and allow-listed.
- Add browser-level tests for HTML/script payload rendering.
