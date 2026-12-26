import os
import smtplib
from email.message import EmailMessage

from dotenv import load_dotenv

load_dotenv()

SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")


def send_invite_email(to_email: str, name: str, token: str) -> None:
    link = f"{FRONTEND_URL}/set-password?token={token}"
    body = (
        f"Hi {name},\n\n"
        "You have been invited to the Ebtikar AI dashboard.\n"
        "Set your password here (the link works for 48 hours):\n"
        f"{link}\n"
    )

    # No email settings yet: print the email in the terminal instead
    if not SMTP_HOST:
        print("\n===== Invite email (not sent: no SMTP settings) =====")
        print(f"To: {to_email}")
        print(body)
        print("=====================================================\n")
        return

    message = EmailMessage()
    message["Subject"] = "Your Ebtikar AI dashboard invite"
    message["From"] = f"Ebtikar AI <{SMTP_USER}>"
    message["To"] = to_email
    message.set_content(body)

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(message)