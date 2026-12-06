# AI Governance Policy

## 1. Purpose and Scope

This policy applies to the Flask-based AI customer support chatbot in this repository. The assistant answers routine customer support questions using an external AI model. It is not authorized to make consequential financial, medical, legal, insurance, or employment decisions.

## 2. Data Protection

Before a user message is added to model context or sent to the AI provider, the application masks detected email addresses as `[EMAIL]` and phone numbers as `[PHONE]`. Conversation context is maintained in the user's Flask session and is limited to the most recent messages. API credentials must be supplied through environment configuration and must never be committed to the repository. The audit log stores event metadata, not raw prompts, passwords, API keys, or tokens.

The current PII control is a basic pattern-based safeguard. It does not guarantee detection of every identifier or remove all sensitive information; production deployment requires additional privacy review and controls appropriate to the data processed.

## 3. Human Oversight

Requests seeking high-impact decisions, including loan or credit decisions, medical diagnosis or prescriptions, legal advice, insurance claim decisions, and hiring or termination decisions, are not sent to the AI model. The application returns a human-review notice and records the status `PENDING_REVIEW`. A real employee dashboard is outside this implementation; the status simulates the handoff required by this laboratory.

## 4. Transparency

The chat interface identifies the service as an AI assistant. Users should be informed that responses are AI-generated and may be inaccurate. Users should not rely on the assistant as the sole source for consequential decisions; such requests are routed for human review.

## 5. Audit Logging

The application records timestamped JSON Lines events for user requests received, PII masking, human review requests, AI responses generated, governance controls triggered, and AI request failures. Logs contain event types and limited operational metadata only. Raw user messages and secrets must not be written to the audit log. Access to and retention of production logs must be restricted according to organizational policy.

## 6. Incident Reporting

Suspected privacy leaks, unsafe outputs, prompt-injection behavior, missing audit events, or bypasses of human review must be reported to the application owner and security owner. The issue should include the approximate time, affected feature, and a sanitized description; reporters must not include passwords, API keys, access tokens, or unnecessary personal information. The application owner should preserve relevant audit metadata, assess impact, apply a mitigation, and document the resolution before redeployment.
