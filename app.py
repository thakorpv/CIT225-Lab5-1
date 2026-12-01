import os
import sqlite3
from pathlib import Path

from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)
PAGE = """
<!doctype html><html lang="en"><meta charset="utf-8">
<title>IT Support Ticket Tracker</title>
<style>
body {font: 18px Arial; max-width: 850px; margin: 40px auto; color: #183047;}
input, button {padding: 10px;} table {width:100%; border-collapse:collapse;}
td,th {padding:12px; border-bottom:1px solid #ddd; text-align:left;}
</style>
<h1>IT Support Ticket Tracker</h1><p>Environment: {{ environment }}</p>
<form method="post" action="/tickets">
<label>Issue <input name="issue" required maxlength="200"></label>
<button>Add ticket</button></form>
<table><tr><th>ID</th><th>Issue</th><th>Status</th><th>Action</th></tr>
{% for ticket in tickets %}
<tr><td>{{ ticket[0] }}</td><td>{{ ticket[1] }}</td><td>{{ ticket[2] }}</td>
<td>{% if ticket[2] == 'Open' %}
<form method="post" action="/tickets/{{ ticket[0] }}/close">
<button>Close</button></form>{% endif %}</td></tr>
{% endfor %}</table></html>
"""


def connect():
    path = Path(os.environ.get("DATABASE_PATH", "data/tickets.db"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS tickets "
               "(id INTEGER PRIMARY KEY, issue TEXT NOT NULL, "
               "status TEXT NOT NULL DEFAULT 'Open')")
    return db


@app.get("/")
def home():
    with connect() as db:
        tickets = db.execute("SELECT * FROM tickets ORDER BY id").fetchall()
    return render_template_string(
        PAGE, tickets=tickets,
        environment=os.environ.get("APP_ENV", "DEV")
    )


@app.post("/tickets")
def create_ticket():
    issue = request.form.get("issue", "").strip()
    if not issue or len(issue) > 200:
        return "Invalid issue", 400
    with connect() as db:
        db.execute("INSERT INTO tickets (issue) VALUES (?)", (issue,))
    return redirect("/")


@app.post("/tickets/<int:ticket_id>/close")
def close_ticket(ticket_id):
    with connect() as db:
        db.execute("UPDATE tickets SET status='Closed' WHERE id=?",
                   (ticket_id,))
    return redirect("/")


@app.get("/health")
def health():
    with connect() as db:
        db.execute("SELECT 1")
    return {"status": "ok"}
