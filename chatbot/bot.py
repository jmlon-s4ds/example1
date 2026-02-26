"""Core chatbot logic with pattern-based responses."""

from __future__ import annotations

import random
import re

PATTERNS: list[tuple[re.Pattern[str], list[str]]] = [
    (
        re.compile(r"\b(hello|hi|hey|greetings|howdy)\b", re.IGNORECASE),
        [
            "Hello! How can I help you today?",
            "Hi there! What can I do for you?",
            "Hey! Nice to chat with you.",
            "Greetings! How may I assist you?",
        ],
    ),
    (
        re.compile(r"\bhow are you\b", re.IGNORECASE),
        [
            "I'm doing great, thanks for asking! How about you?",
            "I'm wonderful! What can I help you with?",
            "Doing well! Ready to chat.",
        ],
    ),
    (
        re.compile(r"\bwhat(?:'s| is) your name\b", re.IGNORECASE),
        [
            "I'm ChatBot, your friendly demo assistant!",
            "You can call me ChatBot.",
            "I'm ChatBot — nice to meet you!",
        ],
    ),
    (
        re.compile(r"\b(help|assist|support)\b", re.IGNORECASE),
        [
            "I'm here to help! You can ask me about the weather, tell me a joke, or just chat.",
            "Sure! Try asking me something — I know a bit about weather, jokes, and more.",
            "Happy to assist! What would you like to know?",
        ],
    ),
    (
        re.compile(r"\b(weather|forecast|temperature)\b", re.IGNORECASE),
        [
            "I don't have live weather data, but I hope it's sunny where you are! ☀️",
            "I can't check the weather right now, but I hope you're having a nice day!",
            "No weather API connected yet — but metaphorically, the forecast is bright! 🌤️",
        ],
    ),
    (
        re.compile(r"\b(joke|funny|laugh)\b", re.IGNORECASE),
        [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
            "Why was the Python developer sad? Because they couldn't C#! 😄",
            "What's a chatbot's favorite snack? Micro-chips! 🍟",
        ],
    ),
    (
        re.compile(r"\b(thanks|thank you|thx)\b", re.IGNORECASE),
        [
            "You're welcome! 😊",
            "Happy to help!",
            "Anytime! Don't hesitate to ask more.",
        ],
    ),
    (
        re.compile(r"\b(bye|goodbye|see you|quit|exit)\b", re.IGNORECASE),
        [
            "Goodbye! Have a wonderful day! 👋",
            "See you later! Take care!",
            "Bye! Come back anytime.",
        ],
    ),
]

DEFAULT_RESPONSES = [
    "Interesting! Tell me more.",
    "I'm not sure I understand. Could you rephrase that?",
    "That's a great thought! Anything else on your mind?",
    "Hmm, I don't have a specific answer for that. Try asking about the weather or a joke!",
    "Could you elaborate? I'd love to help if I can.",
]


class ChatBot:
    """A simple pattern-matching chatbot."""

    def __init__(self) -> None:
        self.history: list[dict[str, str]] = []

    def respond(self, message: str) -> str:
        """Generate a response for the given user message."""
        message = message.strip()
        if not message:
            return "It looks like you sent an empty message. Try saying hello!"

        for pattern, responses in PATTERNS:
            if pattern.search(message):
                reply = random.choice(responses)
                break
        else:
            reply = random.choice(DEFAULT_RESPONSES)

        self.history.append({"role": "user", "content": message})
        self.history.append({"role": "bot", "content": reply})
        return reply

    def get_history(self) -> list[dict[str, str]]:
        """Return the conversation history."""
        return list(self.history)

    def clear_history(self) -> None:
        """Clear the conversation history."""
        self.history.clear()
