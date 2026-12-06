import os
import uuid
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template, session
from openai import OpenAI

from app.audit_logger import write_audit_event
from app.human_review import PENDING_REVIEW, requires_human_review
from app.privacy import mask_pii

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY") or os.urandom(32)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = os.getenv("COOKIE_SECURE", "false").lower() == "true"


def get_openai_client():
    """Create the API client lazily so the app can start without a configured key."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured")
    return OpenAI(api_key=api_key)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    user_input = payload.get("message", "")
    if not isinstance(user_input, str) or not user_input.strip():
        return jsonify({"error": "A non-empty message is required."}), 400
    if len(user_input) > 8000:
        return jsonify({"error": "Message is too long."}), 413

    request_id = str(uuid.uuid4())
    write_audit_event("USER_REQUEST_RECEIVED", details={"request_id": request_id})
    safe_input, pii_detected = mask_pii(user_input)
    if pii_detected:
        write_audit_event("PII_MASKING_TRIGGERED", details={"request_id": request_id})
        write_audit_event("GOVERNANCE_CONTROL_TRIGGERED", details={"request_id": request_id, "control": "PII_MASKING"})

    if requires_human_review(safe_input):
        write_audit_event("HUMAN_REVIEW_REQUESTED", details={"request_id": request_id, "status": PENDING_REVIEW})
        write_audit_event("GOVERNANCE_CONTROL_TRIGGERED", details={"request_id": request_id, "control": "HUMAN_REVIEW"})
        return jsonify({"response": "This request requires human review. It has not been sent to the AI model.", "status": PENDING_REVIEW, "request_id": request_id})

    # Keep a short, per-browser-session history; only masked content is retained.
    history = session.get("conversation", [])
    history.append({"role": "user", "content": safe_input})
    history = history[-10:]

    try:
        client = get_openai_client()
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=history,
        )
        bot_reply = response.choices[0].message.content or "I could not generate a response."
    except Exception:
        write_audit_event("AI_REQUEST_FAILED", details={"request_id": request_id})
        app.logger.exception("AI request failed (request_id=%s)", request_id)
        return jsonify({"error": "The AI service is temporarily unavailable. Please try again later.", "request_id": request_id}), 503

    history.append({"role": "assistant", "content": bot_reply})
    session["conversation"] = history[-10:]
    write_audit_event("AI_RESPONSE_GENERATED", details={"request_id": request_id})
    return jsonify({"response": bot_reply, "status": "COMPLETED", "request_id": request_id})


if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG", "false").lower() == "true")
