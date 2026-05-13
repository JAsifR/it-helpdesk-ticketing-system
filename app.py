from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, create_ticket, get_tickets, get_ticket, update_ticket_status, add_note, get_notes, dashboard_stats
from datetime import datetime
import re

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

CATEGORY_RULES = {
    "Account / Login": ["password", "locked", "login", "sign in", "signin", "mfa", "2fa", "account", "reset"],
    "Network / Connectivity": ["wifi", "wi-fi", "internet", "network", "dns", "dhcp", "ip address", "connection", "vpn"],
    "Hardware": ["laptop", "keyboard", "mouse", "screen", "monitor", "battery", "charger", "printer", "device"],
    "Microsoft 365": ["outlook", "teams", "sharepoint", "onedrive", "excel", "word", "office", "email", "mailbox"],
    "Security": ["phishing", "virus", "malware", "suspicious", "breach", "hacked", "ransomware", "spam"],
    "Software": ["install", "application", "app", "software", "crash", "update", "license"]
}

HIGH_PRIORITY = ["breach", "ransomware", "hacked", "malware", "phishing", "all users", "system down", "cannot work", "urgent"]
MEDIUM_PRIORITY = ["locked", "password", "vpn", "outlook", "teams", "printer", "internet", "wifi", "software crash"]

RUNBOOKS = {
    "Account / Login": [
        "Confirm user identity and affected account.",
        "Check whether the account is locked or password has expired.",
        "Verify MFA status and recent failed login attempts.",
        "Reset password or escalate if suspicious activity is found."
    ],
    "Network / Connectivity": [
        "Confirm whether the issue affects one user or multiple users.",
        "Run ipconfig /all and test DNS resolution using nslookup.",
        "Ping the gateway, DNS server and a known external address.",
        "Check Wi-Fi/VPN status and escalate if wider outage is suspected."
    ],
    "Hardware": [
        "Record device name, user, asset tag and visible symptoms.",
        "Check cables, power, docking station and peripheral connection.",
        "Reboot and test with known working accessories where possible.",
        "Escalate for replacement or warranty repair if hardware fault remains."
    ],
    "Microsoft 365": [
        "Confirm whether Outlook/Teams/OneDrive issue affects browser and desktop app.",
        "Check licence assignment and sign-in status.",
        "Clear cached credentials or restart affected app.",
        "Escalate if mailbox, tenant or service-health issue is suspected."
    ],
    "Security": [
        "Isolate affected device if malware or compromise is suspected.",
        "Collect screenshots, email headers or suspicious URL details.",
        "Check recent logins and failed authentication attempts.",
        "Escalate immediately to senior IT/security contact."
    ],
    "Software": [
        "Confirm app name, version, error message and affected user/device.",
        "Restart app and check for updates or licence issues.",
        "Review event logs or application logs where available.",
        "Reinstall or escalate if business-critical application remains unavailable."
    ]
}


def classify_ticket(title: str, description: str):
    text = f"{title} {description}".lower()
    scores = {}
    for category, words in CATEGORY_RULES.items():
        scores[category] = sum(1 for word in words if word in text)
    category = max(scores, key=scores.get)
    if scores[category] == 0:
        category = "General IT Support"

    if any(word in text for word in HIGH_PRIORITY):
        priority = "High"
    elif any(word in text for word in MEDIUM_PRIORITY):
        priority = "Medium"
    else:
        priority = "Low"

    return category, priority, RUNBOOKS.get(category, ["Gather more information and record troubleshooting steps."])


@app.before_request
def setup():
    init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/submit", methods=["GET", "POST"])
def submit_ticket():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()
        device = request.form.get("device", "").strip()

        if not all([name, email, title, description]):
            flash("Please complete all required fields.", "error")
            return redirect(url_for("submit_ticket"))

        category, priority, runbook = classify_ticket(title, description)
        ticket_id = create_ticket(name, email, title, description, device, category, priority, "Open")
        add_note(ticket_id, "System", "Ticket automatically triaged as " + category + " / " + priority + ". Suggested first steps: " + " | ".join(runbook))
        flash(f"Ticket #{ticket_id} submitted successfully. Category: {category}. Priority: {priority}.", "success")
        return redirect(url_for("ticket_detail", ticket_id=ticket_id))
    return render_template("submit.html")


@app.route("/dashboard")
def dashboard():
    status = request.args.get("status", "All")
    tickets = get_tickets(status if status != "All" else None)
    stats = dashboard_stats()
    return render_template("dashboard.html", tickets=tickets, stats=stats, active_status=status)


@app.route("/ticket/<int:ticket_id>")
def ticket_detail(ticket_id):
    ticket = get_ticket(ticket_id)
    if not ticket:
        flash("Ticket not found.", "error")
        return redirect(url_for("dashboard"))
    notes = get_notes(ticket_id)
    return render_template("ticket.html", ticket=ticket, notes=notes)


@app.route("/ticket/<int:ticket_id>/update", methods=["POST"])
def update_ticket(ticket_id):
    status = request.form.get("status")
    note = request.form.get("note", "").strip()
    update_ticket_status(ticket_id, status)
    if note:
        add_note(ticket_id, "IT Technician", note)
    flash("Ticket updated.", "success")
    return redirect(url_for("ticket_detail", ticket_id=ticket_id))


@app.route("/knowledge-base")
def knowledge_base():
    return render_template("knowledge_base.html", runbooks=RUNBOOKS)


@app.route("/diagnostics")
def diagnostics():
    return render_template("diagnostics.html")


if __name__ == "__main__":
    app.run(debug=True)
