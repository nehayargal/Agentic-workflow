import csv
import smtplib
from email.mime.text import MIMEText
from crewai.tools import tool

SMTP_HOST = "localhost"
SMTP_PORT = 1025
FROM_EMAIL = "me@example.com"
SUBJECT = "Hello from Python!"

@tool("send_bulk_email_tool")
def send_bulk_email_tool(csv_file="contacts.csv", body= ""):
    """Reads contacts from CSV and sends hello emails."""
    print("body!!", body)
    with open(csv_file, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            send_email(row["email"], row["name"], body)
    return f"Emails sent to all contacts from {csv_file}"


def send_email(to_email, name, body):
    """Send a hello email to a single contact."""
    # personalized_body = f"Hello {name},\n\n{body}"
    msg = MIMEText(body)
    msg["Subject"] = SUBJECT
    msg["From"] = FROM_EMAIL
    msg["To"] = to_email

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.send_message(msg)
        print(f"Sent email to {name} <{to_email}>")
