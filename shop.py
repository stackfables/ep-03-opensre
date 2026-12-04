# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""A tiny shop's "track my orders" page: ask for your email, see your own orders.

Standard library only, so it runs anywhere. Everything in it is invented demo data.
Run:  uv run shop.py            then open  http://127.0.0.1:8080/orders?email=ana@example.com
"""
import json
import sqlite3
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

ORDERS = [
    ("ana@example.com", "Linen shirt", 49.0),
    ("ana@example.com", "Canvas tote", 18.5),
    ("ben@example.com", "Wool scarf", 32.0),
    ("cara@example.com", "Leather wallet", 75.0),
    ("dev@example.com", "Ceramic mug", 12.0),
]


def make_database() -> sqlite3.Connection:
    """An in-memory database with a few invented orders."""
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, email TEXT, item TEXT, total REAL)")
    conn.executemany("INSERT INTO orders (email, item, total) VALUES (?, ?, ?)", ORDERS)
    return conn


def find_orders(conn: sqlite3.Connection, email: str) -> list[dict]:
    """The orders placed by `email`."""
    query = "SELECT email, item, total FROM orders WHERE email = ?"
    rows = conn.execute(query, (email,)).fetchall()
    return [{"email": e, "item": i, "total": t} for e, i, t in rows]


class Handler(BaseHTTPRequestHandler):
    conn: sqlite3.Connection

    def do_GET(self) -> None:
        url = urlparse(self.path)
        if url.path != "/orders":
            self.send_error(404)
            return
        email = parse_qs(url.query).get("email", [""])[0]
        body = json.dumps(find_orders(self.conn, email), indent=2).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:  # keep the terminal quiet for the demo
        pass


def main(port: int = 8080) -> None:
    Handler.conn = make_database()
    print(f"Order tracking on http://127.0.0.1:{port}/orders?email=ana@example.com")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 8080)
