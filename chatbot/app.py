"""Flask web application for the demo chatbot."""

from __future__ import annotations

from flask import Flask, jsonify, render_template, request

from chatbot.bot import ChatBot

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static",
)

bot = ChatBot()


@app.route("/")
def index() -> str:
    """Serve the chat UI."""
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat() -> tuple:
    """Handle a chat message and return the bot response."""
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")
    reply = bot.respond(message)
    return jsonify({"reply": reply}), 200


@app.route("/api/history", methods=["GET"])
def history() -> tuple:
    """Return the conversation history."""
    return jsonify({"history": bot.get_history()}), 200


@app.route("/api/clear", methods=["POST"])
def clear() -> tuple:
    """Clear the conversation history."""
    bot.clear_history()
    return jsonify({"status": "ok"}), 200


def main() -> None:
    """Run the development server."""
    app.run(host="0.0.0.0", port=5000, debug=True)


if __name__ == "__main__":
    main()
