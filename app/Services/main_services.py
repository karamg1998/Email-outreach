import smtplib
import os
from email.message import EmailMessage

def send_email(to_email, subject, body):
    msg = EmailMessage()
    msg["From"] = os.getenv("EMAIL")
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.set_content(body)

     # Absolute path to sibling Docs folder
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PDF_PATH = os.path.join(BASE_DIR, "..", "Docs", "Karamveer_Garathi_Resume.pdf")

    with open(PDF_PATH, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="pdf",
            filename="Karamveer_Garathi_Resume.pdf"
        )

    with smtplib.SMTP_SSL(os.getenv("SMTP"), os.getenv("PORT")) as server:
        server.login(os.getenv("EMAIL"), os.getenv("PASSWORD"))
        server.send_message(msg)

    