"""Tests for the Flask web application."""

import json

import pytest

from chatbot.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_index_page(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Demo Chatbot" in resp.data


def test_chat_endpoint(client):
    resp = client.post(
        "/api/chat",
        data=json.dumps({"message": "hello"}),
        content_type="application/json",
    )
    assert resp.status_code == 200
    data = resp.get_json()
    assert "reply" in data
    assert len(data["reply"]) > 0


def test_chat_empty_message(client):
    resp = client.post(
        "/api/chat",
        data=json.dumps({"message": ""}),
        content_type="application/json",
    )
    assert resp.status_code == 200
    data = resp.get_json()
    assert "empty" in data["reply"].lower()


def test_history_endpoint(client):
    client.post(
        "/api/chat",
        data=json.dumps({"message": "hi"}),
        content_type="application/json",
    )
    resp = client.get("/api/history")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "history" in data


def test_clear_endpoint(client):
    resp = client.post("/api/clear")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
