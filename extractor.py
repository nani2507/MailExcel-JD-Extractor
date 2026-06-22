from groq import Groq
import json
import os
from dotenv import load_dotenv


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def extract_jd(body):

    prompt = f"""
You are an HR JD extraction assistant.

Determine whether the email contains a genuine Job Description.

If YES return:

{{
  "is_jd": true,
  "role": "",
  "skills": "",
  "education": "",
  "experience": "",
  "summary": ""
}}

If NO return:

{{
  "is_jd": false,
  "role": "",
  "skills": "",
  "education": "",
  "experience": "",
  "summary": ""
}}

Rules:
1. Extract role, skills, education, experience and summary.
2. Always generate a professional summary in 1-2 sentences if is_jd is true.
3. If a field is not found, return an empty string.
4. Return ONLY valid JSON.
5. Do not include markdown.
6. Do not include ```json blocks.
7. Do not include explanations before or after the JSON.

Email Body:

{body}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    print("\nRAW RESPONSE:")
    print(result)

    try:

        return json.loads(result)

    except Exception as e:

        print("\nJSON ERROR:", e)

        return {
            "is_jd": False,
            "role": "",
            "skills": "",
            "education": "",
            "experience": "",
            "summary": ""
        }