import imaplib
import email
from dotenv import load_dotenv
import os

load_dotenv()

EMAIL = os.getenv("EMAIL")
APP_PASSWORD = os.getenv("APP_PASSWORD")


def test_connection():

    mail = imaplib.IMAP4_SSL("imap.gmail.com")

    mail.login(
        EMAIL,
        APP_PASSWORD
    )

    print("Connected Successfully!")

    mail.logout()


def fetch_last_n_email(n):

    mail = imaplib.IMAP4_SSL(
        "imap.gmail.com"
    )

    mail.login(
        EMAIL,
        APP_PASSWORD
    )

    mail.select("INBOX")

    status, messages = mail.search(
        None,
        "ALL"
    )

    email_ids = messages[0].split()

    last_n_ids = email_ids[-n:]

    emails = []

    for email_id in last_n_ids:

        status, msg_data = mail.fetch(
            email_id,
            "(RFC822)"
        )

        raw_email = msg_data[0][1]

        msg = email.message_from_bytes(
            raw_email
        )

        body = ""

        if msg.is_multipart():

            for part in msg.walk():

                content_type = part.get_content_type()

                if content_type == "text/plain":

                    try:

                        body = part.get_payload(
                            decode=True
                        ).decode(
                            errors="ignore"
                        )

                        break

                    except Exception:

                        pass

        else:

            try:

                body = msg.get_payload(
                    decode=True
                ).decode(
                    errors="ignore"
                )

            except Exception:

                body = ""

        sender = msg.get(
            "From",
            ""
        )

        subject = msg.get(
            "Subject",
            ""
        )

        date = msg.get(
            "Date",
            ""
        )

        message_id = msg.get(
            "Message-ID",
            ""
        )

        email_info = {

            "message_id": message_id,

            "sender": sender,

            "subject": subject,

            "date": date,

            "body": body
        }

        emails.append(
            email_info
        )

    mail.logout()

    return emails