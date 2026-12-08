"""Run with: python server.py, then open http://127.0.0.1:8000."""

import argparse
import hashlib
import hmac
import html
import logging
import secrets
import sqlite3
import time
from contextlib import contextmanager
from http.cookies import CookieError, SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit


APP_DIR = Path(__file__).resolve().parent
HTML_FILE = APP_DIR / "ted.html"
DATABASE_FILE = APP_DIR / "dating_profiles.sqlite3"
PASSWORD_ITERATIONS = 310_000
SESSION_AGE = 30 * 24 * 60 * 60


class AppError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


@contextmanager
def database():
    connection = sqlite3.connect(DATABASE_FILE, timeout=10)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        yield connection
        connection.commit()
    finally:
        connection.close()


def initialize_database():
    with database() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                normalized_name TEXT NOT NULL UNIQUE,
                age INTEGER NOT NULL CHECK (age >= 18 AND age <= 120),
                gender TEXT NOT NULL CHECK (gender IN ('male', 'female')),
                salt BLOB NOT NULL,
                password_hash BLOB NOT NULL,
                created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
            );
            CREATE TABLE IF NOT EXISTS sessions (
                token_hash TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                expires_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS proposals (
                id INTEGER PRIMARY KEY,
                sender_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                recipient_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                status TEXT NOT NULL DEFAULT 'pending'
                    CHECK (status IN ('pending', 'accepted', 'declined')),
                created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
                UNIQUE (sender_id, recipient_id),
                CHECK (sender_id != recipient_id)
            );
            CREATE INDEX IF NOT EXISTS profiles_gender ON users(gender);
            CREATE INDEX IF NOT EXISTS proposals_recipient_status ON proposals(recipient_id, status);
            CREATE INDEX IF NOT EXISTS sessions_expiry ON sessions(expires_at);
            """
        )


def escaped(value):
    return html.escape(str(value), quote=True)


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PASSWORD_ITERATIONS
    )


def create_session(connection, user_id):
    token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(token.encode("ascii")).hexdigest()
    expires_at = int(time.time()) + SESSION_AGE
    connection.execute("DELETE FROM sessions WHERE expires_at <= ?", (int(time.time()),))
    connection.execute(
        "INSERT INTO sessions (token_hash, user_id, expires_at) VALUES (?, ?, ?)",
        (token_hash, user_id, expires_at),
    )
    return f"session={token}; Path=/; HttpOnly; SameSite=Lax; Max-Age={SESSION_AGE}"


class DatingHandler(BaseHTTPRequestHandler):
    server_version = "HeartToHeart/3.0"

    def send_html(self, content, status=200, headers=()):
        body = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def redirect(self, location="/", headers=()):
        self.send_response(303)
        self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.send_header("Cache-Control", "no-store")
        for name, value in headers:
            self.send_header(name, value)
        self.end_headers()

    def read_form(self):
        if self.headers.get_content_type() != "application/x-www-form-urlencoded":
            raise AppError(415, "Please submit the form from the website.")
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise AppError(400, "Invalid form submission.") from None
        if length < 0 or length > 16_384:
            raise AppError(413, "The form is too large.")
        try:
            values = parse_qs(self.rfile.read(length).decode("utf-8"), keep_blank_values=True)
        except UnicodeDecodeError:
            raise AppError(400, "The form contains invalid text.") from None
        return {key: value[-1] for key, value in values.items()}

    def signed_in_user(self, connection):
        cookies = SimpleCookie()
        try:
            cookies.load(self.headers.get("Cookie", ""))
        except CookieError:
            return None
        session = cookies.get("session")
        if session is None:
            return None
        token_hash = hashlib.sha256(session.value.encode("utf-8")).hexdigest()
        return connection.execute(
            """
            SELECT users.id, users.name, users.age, users.gender
            FROM sessions JOIN users ON users.id = sessions.user_id
            WHERE sessions.token_hash = ? AND sessions.expires_at > ?
            """,
            (token_hash, int(time.time())),
        ).fetchone()

    def do_GET(self):
        parsed = urlsplit(self.path)
        if parsed.path != "/":
            self.send_html(self.auth_page("login", "Page not found."), 404)
            return
        query = parse_qs(parsed.query, keep_blank_values=True)
        try:
            with database() as connection:
                user = self.signed_in_user(connection)
                if user is None:
                    mode = query.get("mode", ["register"])[0]
                    page = self.auth_page(mode, query.get("message", [""])[0])
                else:
                    page = self.dashboard_page(
                        connection,
                        user,
                        query.get("message", [""])[0],
                        query.get("celebrate", [""])[0] == "1",
                    )
            self.send_html(page)
        except sqlite3.Error:
            logging.exception("Could not render the site.")
            self.send_html(self.auth_page("login", "The site could not load profiles."), 500)

    def do_POST(self):
        path = urlsplit(self.path).path
        try:
            form = self.read_form()
            if path == "/register":
                self.register(form)
            elif path == "/login":
                self.login(form)
            elif path == "/logout":
                self.logout()
            elif path == "/proposals":
                self.send_proposal(form)
            elif path == "/respond":
                self.respond(form)
            else:
                raise AppError(404, "Page not found.")
        except AppError as error:
            mode = "login" if path in ("/register", "/login") else None
            location = f"/?mode={mode}&message={quote(str(error))}" if mode else f"/?message={quote(str(error))}"
            self.redirect(location)
        except sqlite3.IntegrityError:
            message = (
                "That login name is already registered. Please log in instead."
                if path == "/register"
                else "You have already sent a request to this person."
            )
            location = f"/?mode=login&message={quote(message)}" if path == "/register" else f"/?message={quote(message)}"
            self.redirect(location)
        except sqlite3.Error:
            logging.exception("Database error while processing form.")
            self.redirect(f"/?message={quote('Could not save that. Please try again.')}")

    def register(self, form):
        name = form.get("name", "").strip()
        age_text = form.get("age", "")
        gender = form.get("gender", "")
        password = form.get("password", "")
        if len(name) < 2 or len(name) > 40 or any(ord(char) < 32 for char in name):
            raise AppError(400, "Name must be 2–40 characters.")
        try:
            age = int(age_text)
        except ValueError:
            raise AppError(400, "Enter a valid age.") from None
        if not 18 <= age <= 120:
            raise AppError(400, "You must be at least 18 years old.")
        if gender not in ("male", "female"):
            raise AppError(400, "Choose male or female.")
        if not 8 <= len(password) <= 128:
            raise AppError(400, "Password must be 8–128 characters.")
        salt = secrets.token_bytes(16)
        password_hash = hash_password(password, salt)
        with database() as connection:
            cursor = connection.execute(
                """
                INSERT INTO users (name, normalized_name, age, gender, salt, password_hash)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (name, name.casefold(), age, gender, salt, password_hash),
            )
            session_cookie = create_session(connection, cursor.lastrowid)
        self.redirect("/", (("Set-Cookie", session_cookie),))

    def login(self, form):
        name = form.get("name", "").strip()
        password = form.get("password", "")
        with database() as connection:
            user = connection.execute(
                "SELECT id, salt, password_hash FROM users WHERE normalized_name = ?",
                (name.casefold(),),
            ).fetchone()
            valid = user is not None and hmac.compare_digest(
                hash_password(password, user["salt"]), user["password_hash"]
            )
            if not valid:
                raise AppError(401, "Name or password is incorrect.")
            session_cookie = create_session(connection, user["id"])
        self.redirect("/", (("Set-Cookie", session_cookie),))

    def logout(self):
        cookies = SimpleCookie()
        try:
            cookies.load(self.headers.get("Cookie", ""))
        except CookieError:
            cookies = SimpleCookie()
        session = cookies.get("session")
        if session is not None:
            token_hash = hashlib.sha256(session.value.encode("utf-8")).hexdigest()
            with database() as connection:
                connection.execute("DELETE FROM sessions WHERE token_hash = ?", (token_hash,))
        self.redirect("/", (("Set-Cookie", "session=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0"),))

    def send_proposal(self, form):
        recipient_id = form.get("recipient_id", "")
        if not recipient_id.isdecimal():
            raise AppError(400, "Choose a valid profile.")
        with database() as connection:
            user = self.signed_in_user(connection)
            if user is None:
                raise AppError(401, "Please log in first.")
            recipient = connection.execute(
                "SELECT id FROM users WHERE id = ?", (int(recipient_id),)
            ).fetchone()
            if recipient is None:
                raise AppError(404, "That profile is not available.")
            if recipient["id"] == user["id"]:
                raise AppError(400, "You cannot send a request to yourself.")
            connection.execute(
                "INSERT INTO proposals (sender_id, recipient_id) VALUES (?, ?)",
                (user["id"], recipient["id"]),
            )
        self.redirect(f"/?message={quote('Your request has been sent.')}")

    def respond(self, form):
        proposal_id = form.get("proposal_id", "")
        status = form.get("status", "")
        if not proposal_id.isdecimal() or status not in ("accepted", "declined"):
            raise AppError(400, "Choose Yes or No for a valid request.")
        with database() as connection:
            user = self.signed_in_user(connection)
            if user is None:
                raise AppError(401, "Please log in first.")
            cursor = connection.execute(
                """
                UPDATE proposals SET status = ?
                WHERE id = ? AND recipient_id = ? AND status = 'pending'
                """,
                (status, int(proposal_id), user["id"]),
            )
            if cursor.rowcount == 0:
                raise AppError(404, "This request is unavailable or already answered.")
        if status == "accepted":
            self.redirect(f"/?message={quote('You said yes! Congratulations!')}&celebrate=1")
        else:
            self.redirect(f"/?message={quote('You said no. Your answer was saved.')}")

    def document(self, page, celebration=""):
        template = HTML_FILE.read_text(encoding="utf-8")
        return template.replace("{{PAGE}}", page).replace("{{CELEBRATION}}", celebration)

    def auth_page(self, mode, message=""):
        if mode not in ("login", "register"):
            mode = "register"
        register = mode == "register"
        alert = f'<div class="notice" role="status">{escaped(message)}</div>' if message else ""
        if register:
            form = """
            <nav class="auth-switch" aria-label="Account">
              <a class="active" href="/?mode=register">Create profile</a>
              <a href="/?mode=login">Log in</a>
            </nav>
            <form action="/register" method="post">
              <label for="name">Your name (also your login ID)</label>
              <input id="name" name="name" minlength="2" maxlength="40" autocomplete="name" placeholder="Choose a unique name" required>
              <label for="age">Your age (18+)</label>
              <input id="age" name="age" type="number" min="18" max="120" inputmode="numeric" placeholder="Your age" required>
              <label for="gender">I am</label>
              <select id="gender" name="gender" required>
                <option value="" selected disabled>Choose your gender</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
              </select>
              <label for="password">Create a password</label>
              <input id="password" name="password" type="password" minlength="8" maxlength="128" autocomplete="new-password" placeholder="At least 8 characters" required>
              <button class="primary" type="submit">Create my profile</button>
            </form>
            <p class="helper">Your name must be unique and is also your login ID. Save your password so you can log in again. Your profile and age are shown only to signed-in users of the opposite gender.</p>
            """
        else:
            form = """
            <nav class="auth-switch" aria-label="Account">
              <a href="/?mode=register">Create profile</a>
              <a class="active" href="/?mode=login">Log in</a>
            </nav>
            <form action="/login" method="post">
              <label for="name">Login ID / your name</label>
              <input id="name" name="name" maxlength="40" autocomplete="username" placeholder="The name you registered with" required>
              <label for="password">Password</label>
              <input id="password" name="password" type="password" maxlength="128" autocomplete="current-password" placeholder="Your password" required>
              <button class="primary" type="submit">Log in</button>
            </form>
            <p class="helper">Use the exact name and password you chose when creating your profile.</p>
            """
        title = "Create your profile" if register else "Welcome back"
        subtitle = "Join, set up your profile, and discover people." if register else "Log in to discover profiles and check your requests."
        return self.document(
            f"""
            <main class="auth-wrap">
              <section class="auth-card">
                <p class="eyebrow">Heart to Heart</p>
                <h1>{title}</h1>
                <p class="muted">{subtitle}</p>
                {alert}
                {form}
              </section>
            </main>
            """
        )

    def profile_cards(self, profiles, request_statuses):
        if not profiles:
            return '<p class="empty">No profiles to show yet. Come back later to discover someone new.</p>'
        cards = []
        for profile in profiles:
            status = request_statuses.get(profile["id"])
            if status == "pending":
                button = '<button class="secondary" type="button" disabled>Request sent</button>'
            elif status == "received":
                button = '<button class="secondary" type="button" disabled>See your request below</button>'
            elif status == "accepted":
                button = '<button class="secondary" type="button" disabled>Connected ♥</button>'
            elif status == "declined":
                button = '<button class="secondary" type="button" disabled>Request answered</button>'
            else:
                button = (
                    f'<form action="/proposals" method="post">'
                    f'<input type="hidden" name="recipient_id" value="{profile["id"]}">'
                    f'<button class="send" type="submit">Send request</button></form>'
                )
            symbol = "♀" if profile["gender"] == "female" else "♂"
            gender_name = "Female" if profile["gender"] == "female" else "Male"
            cards.append(
                f"""
                <article class="profile-card">
                  <div class="profile-art" aria-hidden="true">{symbol}</div>
                  <div class="profile-content">
                    <h3>{escaped(profile["name"])}</h3>
                    <p>{escaped(profile["age"])} years old · {gender_name} · Profile #{profile["id"]}</p>
                    {button}
                  </div>
                </article>
                """
            )
        return "".join(cards)

    def request_rows(self, requests, incoming):
        if not requests:
            message = "No requests for you yet." if incoming else "You have not sent any requests yet."
            return f'<p class="empty">{message}</p>'
        rows = []
        for request in requests:
            name = request["sender_name"] if incoming else request["recipient_name"]
            meta = f'{escaped(name)} · {escaped(request["age"])} years old'
            if incoming and request["status"] == "pending":
                action = f"""
                <div class="request-actions">
                  <form action="/respond" method="post">
                    <input type="hidden" name="proposal_id" value="{request["id"]}">
                    <input type="hidden" name="status" value="accepted">
                    <button class="accept" type="submit">Yes</button>
                  </form>
                  <form action="/respond" method="post">
                    <input type="hidden" name="proposal_id" value="{request["id"]}">
                    <input type="hidden" name="status" value="declined">
                    <button class="decline" type="submit">No</button>
                  </form>
                </div>
                """
            elif request["status"] == "accepted":
                action = '<strong class="status accepted">Connected ♥</strong>'
            elif request["status"] == "declined":
                action = '<span class="status">Declined</span>'
            else:
                action = '<span class="status">Waiting for their answer</span>'
            rows.append(f'<article class="request-row"><p>{meta}</p>{action}</article>')
        return "".join(rows)

    def dashboard_page(self, connection, user, message="", celebrate=False):
        profiles = connection.execute(
            """
            SELECT id, name, age, gender FROM users
            WHERE id != ? ORDER BY created_at DESC, id DESC
            """,
            (user["id"],),
        ).fetchall()
        incoming = connection.execute(
            """
            SELECT p.id, p.status, p.created_at, sender.name AS sender_name, sender.age
            FROM proposals p JOIN users sender ON sender.id = p.sender_id
            WHERE p.recipient_id = ? ORDER BY p.id DESC
            """,
            (user["id"],),
        ).fetchall()
        outgoing = connection.execute(
            """
            SELECT p.id, p.status, p.created_at, recipient.name AS recipient_name, recipient.age
            FROM proposals p JOIN users recipient ON recipient.id = p.recipient_id
            WHERE p.sender_id = ? ORDER BY p.id DESC
            """,
            (user["id"],),
        ).fetchall()
        request_statuses = {row["recipient_id"]: row["status"] for row in connection.execute(
            "SELECT recipient_id, status FROM proposals WHERE sender_id = ?", (user["id"],)
        )}
        for relationship in connection.execute(
            """
            SELECT sender_id, recipient_id, status FROM proposals
            WHERE sender_id = ? OR recipient_id = ?
            """,
            (user["id"], user["id"]),
        ):
            other_id = (
                relationship["recipient_id"]
                if relationship["sender_id"] == user["id"]
                else relationship["sender_id"]
            )
            candidate = (
                relationship["status"]
                if relationship["sender_id"] == user["id"]
                else "received" if relationship["status"] == "pending"
                else relationship["status"]
            )
            existing = request_statuses.get(other_id)
            if existing != "accepted" and (candidate == "accepted" or existing is None):
                request_statuses[other_id] = candidate
        matches = []
        for row in incoming:
            if row["status"] == "accepted":
                matches.append(row["sender_name"])
        for row in outgoing:
            if row["status"] == "accepted":
                matches.append(row["recipient_name"])
        matches = list(dict.fromkeys(matches))
        message_html = (
            f'<div class="notice{" success" if celebrate else ""}" role="status">{escaped(message)}</div>'
            if message
            else ""
        )
        match_html = (
            '<section class="panel"><div class="match-celebration">'
            '<span class="match-teddy" role="img" aria-label="Teddy bear">🧸</span>'
            + f'<div><h2>It’s a match!</h2><p>You and {escaped(", ".join(matches))} said yes. Here’s to something lovely!</p></div></div>'
            + '<h2>Your connections</h2><div class="matches">'
            + "".join(f'<div class="match-card"><span class="match-heart" aria-hidden="true">♥</span>{escaped(name)}</div>' for name in matches)
            + "</div></section>"
            if matches
            else ""
        )
        celebration = ""
        if celebrate:
            colors = ("#d94f78", "#ef7895", "#bd5a9b", "#f4a6bd")
            celebration = '<div class="celebration" aria-hidden="true">'
            for index in range(26):
                x = (index * 37) % 100
                delay = (index % 7) / 10
                size = 18 + (index * 13) % 24
                drift = (index * 29) % 100 - 50
                celebration += (
                    f'<span style="--x:{x}%;--delay:{delay}s;--d:3s;--s:{size}px;'
                    f'--drift:{drift}px;--c:{colors[index % len(colors)]}">♥</span>'
                )
            celebration += "</div>"
        gender_label = "Male" if user["gender"] == "male" else "Female"
        dashboard = f"""
        <header>
          <a class="brand" href="/"><span>♥</span>Heart to Heart</a>
          <div class="header-user"><strong>Hi, {escaped(user["name"])} · {escaped(user["age"])}</strong>
            <form action="/logout" method="post"><button class="signout" type="submit">Log out</button></form>
          </div>
        </header>
        <main>
          {message_html}
          <section class="welcome">
            <p class="eyebrow">{gender_label} profile · Profile #{user["id"]}</p>
            <h1 class="page-title">Discover people</h1>
            <p class="muted">Browse male and female profiles, then send a proposal to someone you would like to know.</p>
          </section>
          <section class="profile-grid" aria-label="Profiles">
            {self.profile_cards(profiles, request_statuses)}
          </section>
          {match_html}
          <section class="panel">
            <h2>Requests for you</h2>
            <div class="request-list">{self.request_rows(incoming, True)}</div>
          </section>
          <section class="panel">
            <h2>Requests you sent</h2>
            <div class="request-list">{self.request_rows(outgoing, False)}</div>
          </section>
          <p class="footer muted">Your profile is visible only to signed-in users. You must be 18 or older to use this site.</p>
        </main>
        """
        return self.document(dashboard, celebration)

    def log_message(self, format_string, *args):
        logging.info("%s - %s", self.address_string(), format_string % args)


def main():
    parser = argparse.ArgumentParser(description="Run the Heart to Heart profile website.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    initialize_database()
    server = ThreadingHTTPServer((args.host, args.port), DatingHandler)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    print(f"Heart to Heart is running at http://{args.host}:{args.port}/")
    print("Keep this terminal open while using the site. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
