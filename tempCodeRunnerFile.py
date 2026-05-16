from flask import Flask, render_template, request, redirect, session, jsonify, send_file
from detector import detect_attack
from risk_engine import calculate_risk
from security_logger import log_event
from metrics import dashboard_metrics, ip_analytics

app = Flask(__name__)
app.secret_key = "sentinelshield-secret"

# ---------------- AUTH ---------------- #

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "sentinel":
            session["user"] = "admin"
            return redirect("/")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

def protected():
    return "user" in session

# ---------------- MAIN UI ---------------- #

@app.route("/")
def home():
    if not protected():
        return redirect("/login")
    return render_template("index.html")

@app.route("/inspect", methods=["POST"])
def inspect():
    if not protected():
        return redirect("/login")

    payload = request.form["payload"]
    ip = request.remote_addr

    attack = detect_attack(payload)
    if attack:
        risk = calculate_risk(attack)
        log_event({
            "source_ip": ip,
            "attack_type": attack,
            "risk": risk,
            "decision": "BLOCKED"
        })
        return render_template("index.html", result="BLOCKED", attack=attack)

    log_event({
        "source_ip": ip,
        "attack_type": "NONE",
        "risk": 0,
        "decision": "ALLOWED"
    })
    return render_template("index.html", result="ALLOWED", attack="None")

# ---------------- DASHBOARD ---------------- #

@app.route("/dashboard")
def dashboard():
    if not protected():
        return redirect("/login")
    return render_template("dashboard.html")

@app.route("/api/dashboard")
def api_dashboard():
    return jsonify(dashboard_metrics())

@app.route("/api/ip-analytics")
def api_ip():
    return jsonify(ip_analytics())

@app.route("/export-logs")
def export_logs():
    return send_file("logs/security.log", as_attachment=True)

# ---------------- RUN ---------------- #

if __name__ == "__main__":
    app.run(debug=False)
