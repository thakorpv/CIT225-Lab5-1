from app import app


def test_ticket_lifecycle(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "tickets.db"))
    with app.test_client() as client:
        assert client.get("/health").status_code == 200
        assert client.post("/tickets", data={"issue": ""}).status_code == 400
        assert client.post("/tickets", data={"issue": "VPN issue"}).status_code == 302
        assert b"VPN issue" in client.get("/").data
        assert client.post("/tickets/1/close").status_code == 302
        assert b"Closed" in client.get("/").data
    with app.test_client() as client:
        assert b"VPN issue" in client.get("/").data


def test_html_escaping(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "tickets.db"))
    with app.test_client() as client:
        client.post("/tickets", data={"issue": "<script>alert(1)</script>"})
        assert b"<script>alert(1)</script>" not in client.get("/").data
