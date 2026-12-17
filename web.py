import os
from functools import wraps
from flask import Flask, request, redirect, url_for, session, render_template_string, flash
from smartlock.actuator import create_lock
from smartlock.logger import log_event
from smartlock.access import is_authorized_label

PAGE = """
<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Smart Lock Dashboard</title></head>
<body style="font-family:Arial;max-width:720px;margin:40px auto;padding:0 16px">
<h1>Face Recognition Smart Lock</h1>
<p>Local prototype dashboard</p>
{% with messages = get_flashed_messages() %}{% for m in messages %}<p>{{m}}</p>{% endfor %}{% endwith %}
{% if logged_in %}
<p>Signed in as {{username}}</p>
<form method="post" action="/unlock"><button type="submit">Request unlock</button></form>
<form method="post" action="/logout"><button type="submit">Log out</button></form>
<p><small>Manual unlock is a privileged action. Keep this dashboard on a trusted network.</small></p>
{% else %}
<form method="post" action="/login">
<label>Username <input name="username" required></label><br><br>
<label>Password <input name="password" type="password" required></label><br><br>
<button type="submit">Log in</button></form>
{% endif %}
</body></html>
"""

def create_app(lock=None):
    app = Flask(__name__)
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "development-only-change-me")
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    lock = lock or create_lock()

    def login_required(fn):
        @wraps(fn)
        def wrapped(*args, **kwargs):
            if not session.get("username"):
                return redirect(url_for("home"))
            return fn(*args, **kwargs)
        return wrapped

    @app.route("/", methods=["GET"])
    def home():
        return render_template_string(PAGE, logged_in=bool(session.get("username")),
                                      username=session.get("username", ""))

    @app.route("/login", methods=["POST"])
    def login():
        expected_user = os.environ.get("DASHBOARD_USERNAME")
        expected_password = os.environ.get("DASHBOARD_PASSWORD")
        if not expected_user or not expected_password:
            flash("Dashboard credentials are not configured in environment.")
            return redirect(url_for("home"))
        if request.form.get("username") == expected_user and request.form.get("password") == expected_password:
            session["username"] = expected_user
            return redirect(url_for("home"))
        flash("Invalid login.")
        return redirect(url_for("home"))

    @app.route("/logout", methods=["POST"])
    def logout():
        session.clear()
        return redirect(url_for("home"))

    @app.route("/unlock", methods=["POST"])
    @login_required
    def unlock():
        # Dashboard unlock request is a local administrative action.
        lock.unlock()
        log_event("dashboard_manual_unlock", session.get("username", "admin"))
        flash("Unlock request sent to lock interface.")
        return redirect(url_for("home"))

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=False)
