from app import app


def test_index():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Hello from Flask"


def test_healthz():
    res = app.test_client().get("/healthz")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_index_version_from_env(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "abc123")
    res = app.test_client().get("/")
    assert res.get_json()["version"] == "abc123"


def test_hello_name():
    res = app.test_client().get("/hello/Monsieur-Tricarico")
    assert res.status_code == 200
    assert res.get_json() == {"message": "Hello Monsieur-Tricarico"}


def test_unknown_route_returns_404():
    res = app.test_client().get("/does-not-exist")
    assert res.status_code == 404
