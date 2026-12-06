# Flask OpenAI Chatbot — Security Pipeline

A Flask chatbot extended with privacy controls, human-review routing, audit events, and automated security checks.

## Features
- POST /chat and GET /health endpoints.
- Email and phone masking before provider submission.
- Human-review routing for selected high-impact financial, medical, legal, insurance, and employment requests.
- Timestamped JSONL audit events containing metadata rather than raw prompts.
- Per-browser-session conversation history and safe text rendering in the browser.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY="your-test-key"
export FLASK_SECRET_KEY="replace-with-a-long-random-value"
python run.py
```

Open http://localhost:5000; health check: http://localhost:5000/health.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Docker

```bash
docker build -t flask-openai-chatbot:latest .
docker run --rm -p 5000:5000 -e OPENAI_API_KEY="$OPENAI_API_KEY" -e FLASK_SECRET_KEY="$FLASK_SECRET_KEY" flask-openai-chatbot:latest
```

## Security pipeline
GitHub Actions runs unit tests, Bandit, custom Semgrep rules, pip-audit, Docker build, Trivy image scan, and an OWASP ZAP baseline scan. Reports are uploaded as a security-reports workflow artifact even when a scanner reports findings.

## AI security scope
The AI security tests verify application-level input handling using a mocked provider. They do not prove live-LLM resistance to prompt injection or system-prompt extraction. See reports/ai-security-report.md.

## Governance documentation
See governance/ai-governance-policy.md and governance/risk-register.csv.

## Production notes
Set a strong FLASK_SECRET_KEY, enable secure cookies behind HTTPS (COOKIE_SECURE=true), configure log retention and access controls, and run a live-model security assessment before deployment. Pattern-based PII masking does not guarantee complete anonymization.
