"""Send the digest over SMTP. Works with a Gmail app password out of the box."""
from __future__ import annotations

import os
import smtplib
import ssl
from email.message import EmailMessage


class MailConfigError(RuntimeError):
    pass


def send(subject: str, html_body: str, text_body: str) -> None:
    host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
    port = int(os.environ.get("SMTP_PORT", "465"))
    user = os.environ.get("SMTP_USER")
    password = os.environ.get("SMTP_PASS")
    to_addr = os.environ.get("MAIL_TO") or user
    from_addr = os.environ.get("MAIL_FROM") or user

    missing = [n for n, v in (("SMTP_USER", user), ("SMTP_PASS", password), ("MAIL_TO", to_addr)) if not v]
    if missing:
        raise MailConfigError("missing secrets: " + ", ".join(missing))

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = from_addr
    msg["To"] = to_addr
    msg.set_content(text_body)
    msg.add_alternative(html_body, subtype="html")

    context = ssl.create_default_context()
    if port == 465:
        with smtplib.SMTP_SSL(host, port, context=context, timeout=60) as s:
            s.login(user, password)
            s.send_message(msg)
    else:
        with smtplib.SMTP(host, port, timeout=60) as s:
            s.starttls(context=context)
            s.login(user, password)
            s.send_message(msg)
