from database import init_db, create_ticket, add_note

sample_tickets = [
    ("Aisha Khan", "aisha.khan@example.com", "Outlook keeps asking for my password", "Outlook signs me out every hour and keeps asking me to enter my password again.", "LON-LAP-014", "Microsoft 365", "Medium", "Open"),
    ("Daniel Smith", "daniel.smith@example.com", "Cannot connect to office Wi-Fi", "My laptop connects to mobile hotspot but not the office Wi-Fi. I need access for a meeting.", "LON-LAP-022", "Network / Connectivity", "Medium", "In Progress"),
    ("Priya Patel", "priya.patel@example.com", "Suspicious email asking for password reset", "I received an email that looks like Microsoft asking me to reset my password through a strange link.", "LON-LAP-008", "Security", "High", "Open"),
    ("Mohammed Ali", "mohammed.ali@example.com", "Printer not responding", "The finance printer shows offline and will not print invoices from my laptop.", "LON-LAP-031", "Hardware", "Medium", "Resolved")
]

init_db()
for ticket in sample_tickets:
    ticket_id = create_ticket(*ticket)
    add_note(ticket_id, "System", "Sample ticket created for demonstration and testing.")
print("Sample tickets added.")
