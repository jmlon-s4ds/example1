"""Tests for the chatbot core logic."""

from chatbot.bot import ChatBot


def test_greeting_response():
    bot = ChatBot()
    reply = bot.respond("hello")
    assert reply, "Expected a non-empty reply"
    assert any(
        word in reply.lower() for word in ["hello", "hi", "hey", "greetings"]
    ), f"Expected greeting reply, got: {reply}"


def test_empty_message():
    bot = ChatBot()
    reply = bot.respond("")
    assert "empty" in reply.lower()


def test_whitespace_message():
    bot = ChatBot()
    reply = bot.respond("   ")
    assert "empty" in reply.lower()


def test_joke_response():
    bot = ChatBot()
    reply = bot.respond("tell me a joke")
    assert reply, "Expected a joke reply"


def test_history_tracking():
    bot = ChatBot()
    bot.respond("hi")
    history = bot.get_history()
    assert len(history) == 2
    assert history[0]["role"] == "user"
    assert history[0]["content"] == "hi"
    assert history[1]["role"] == "bot"


def test_clear_history():
    bot = ChatBot()
    bot.respond("hi")
    bot.clear_history()
    assert len(bot.get_history()) == 0


def test_multiple_messages():
    bot = ChatBot()
    bot.respond("hello")
    bot.respond("tell me a joke")
    bot.respond("thanks")
    assert len(bot.get_history()) == 6


def test_default_response():
    bot = ChatBot()
    reply = bot.respond("asdfghjkl random gibberish xyz")
    assert reply, "Expected a default reply for unknown input"
