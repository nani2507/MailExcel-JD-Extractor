from gmail_fetcher import fetch_last_n_email
from extractor import extract_jd
from excel_export import export_to_excel
from db import create_table, save_jd, email_exists

create_table()

emails = fetch_last_n_email(5)

excel_rows = []

for email in emails:

    # Skip if already stored
    if email_exists(email["message_id"]):

        print(
            "Already Exists:",
            email["message_id"]
        )

        continue

    result = extract_jd(
        email["body"]
    )

    if result["is_jd"]:

        save_jd(
            email["message_id"],
            email["date"],
            email["sender"],
            result["role"],
            result["skills"],
            result["education"],
            result["experience"],
            result["summary"],
            email["body"]
        )

        excel_rows.append(
            {
                "Date": email["date"],
                "Sender": email["sender"],
                "Role": result["role"],
                "Skills": result["skills"],
                "Education": result["education"],
                "Experience": result["experience"],
                "Summary": result["summary"]
            }
        )

print(
    f"Found {len(excel_rows)} NEW JD emails"
)

if len(excel_rows) > 0:

    export_to_excel(
        excel_rows
    )

else:

    print(
        "No new JD emails found."
    )