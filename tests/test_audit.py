from demo_app.audit import REDACTED, sanitize_event


def test_sanitize_event_redacts_sensitive_fields():
    raw = {
        "action": "login",
        "user": "alice",
        "password": "super-secret-password",
        "meta": {"api_key": "sk-demo-value", "token": "tok-demo-value", "ip": "127.0.0.1"},
    }
    cleaned = sanitize_event(raw)
    assert cleaned["action"] == "login"
    assert cleaned["password"] == REDACTED
    assert cleaned["meta"]["api_key"] == REDACTED
    assert cleaned["meta"]["token"] == REDACTED
    assert cleaned["meta"]["ip"] == "127.0.0.1"
