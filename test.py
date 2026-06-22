import imaplib

EMAIL = "lattala.nishanth@outlook.com"
PASSWORD = "ttskhxqknwosqdnt"

try:
     mail = imaplib.IMAP4_SSL(
         "outlook.office365.com",
         993
     )

     mail.login(EMAIL, PASSWORD)

     print("SUCCESS")
except Exception as e:
     print("ERROR:", e)