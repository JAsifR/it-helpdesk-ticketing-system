# Smart IT Helpdesk Ticketing System

A full-stack internal IT helpdesk portal built with Python, Flask and SQLite. The project simulates real first-line IT support workflows: users submit tickets, the system categorises and prioritises issues, and an IT technician manages ticket status from an admin dashboard.

## Why this project exists
This project was created as a practical IT Support portfolio project. It demonstrates ticket handling, troubleshooting documentation, issue triage, technician notes and basic support automation.

## Features
- User-facing ticket submission form
- SQLite database for ticket storage
- Admin dashboard for open, in-progress and resolved tickets
- Automatic category and priority classification
- Ticket detail pages with technician notes
- Knowledge base with first-line support runbooks
- PowerShell diagnostic script for Windows support checks
- Sample tickets for demonstration

## Support categories
- Account / Login
- Network / Connectivity
- Hardware
- Microsoft 365
- Security
- Software
- General IT Support

## Tech stack
- Python
- Flask
- SQLite
- HTML/CSS
- JavaScript-ready frontend structure
- PowerShell diagnostic script

## How to run locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python seed.py
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Suggested demo tickets
Try submitting these examples:

- “Outlook keeps asking for my password”
- “Cannot connect to office Wi-Fi”
- “Suspicious email asking me to reset my password”
- “Printer not responding”
- “Laptop running very slow”

## CV-ready description
**Smart IT Helpdesk Ticketing System | Python, Flask, SQLite, HTML/CSS, PowerShell**
- Built a full-stack IT helpdesk web application allowing users to submit technical support tickets, track issue status and view first-line troubleshooting guidance.
- Developed automated ticket triage logic to categorise issues by support area and priority, including account lockouts, Wi-Fi faults, Microsoft 365 issues, hardware faults and security alerts.
- Created an admin dashboard for open, in-progress and resolved tickets, with technician notes, resolution tracking and reusable support runbooks.

## Future improvements
- Add login authentication for users and technicians
- Add email notifications for new tickets
- Add AI ticket triage using OpenAI or Claude API
- Add charts for ticket volume by category and priority
- Connect diagnostic script output to tickets
- Deploy to Render or Railway
