"""Flask web application for Cyber Shield – Cyber Safety Chatbot."""

from flask import Flask, jsonify, render_template, request
from chatbot import WELCOME_MESSAGE, get_bot_response

app = Flask(__name__)

MAX_MESSAGE_LENGTH = 500


@app.route("/", methods=["GET"])
def index():
    """Render the main Cyber Shield chatbot page."""
    return render_template("index.html", welcome_message=WELCOME_MESSAGE)


@app.route("/chat", methods=["POST"])
def chat():
    """Handle incoming chat messages and return a rule-based response."""
    if not request.is_json:
        return jsonify({"error": "Request must be JSON."}), 400

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON payload."}), 400

    user_message = data.get("message", "")
    if not isinstance(user_message, str) or not user_message.strip():
        return jsonify({"error": "Message cannot be empty."}), 400

    if len(user_message) > MAX_MESSAGE_LENGTH:
        return (
            jsonify(
                {
                    "error": (
                        f"Message is too long. Please keep it under {MAX_MESSAGE_LENGTH} characters."
                    )
                }
            ),
            400,
        )

    result = get_bot_response(user_message)
    return jsonify(result), 200


@app.route("/health", methods=["GET"])
def health():
    """Simple health check endpoint."""
    return jsonify({"status": "ok"}), 200


@app.errorhandler(404)
def not_found(_error):
    """Return JSON error for unknown API routes."""
    return jsonify({"error": "Resource not found."}), 404


@app.errorhandler(405)
def method_not_allowed(_error):
    """Return JSON error for unsupported HTTP methods."""
    return jsonify({"error": "Method not allowed."}), 405


@app.errorhandler(500)
def internal_error(_error):
    """Return JSON error for unexpected server failures."""
    return jsonify({"error": "An unexpected server error occurred."}), 500


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
