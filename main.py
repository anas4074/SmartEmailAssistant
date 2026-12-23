from reply import generate_reply
import os
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel
from rules import classify_email
from database import create_table, save_email, show_emails

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

client = genai.Client(api_key=api_key)

class EmailAnalysis(BaseModel):
    category: str
    priority: str
    summary: str
    request: str

def analyze_email(email):

    rule_result = classify_email(email)

    if rule_result is not None:
        print("Using Python Rules")
        return rule_result

    print("Using Gemini AI")

    prompt = f"""
    Analyze this email.

    Category must be one of:
    Billing, Complaint, Inquiry, Feedback, Spam.

    Priority must be one of:
    High, Medium, Low.

    Extract the customer's request.

    Email:
    {email}
    """

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": EmailAnalysis
        }
    )

    result = EmailAnalysis.model_validate_json(response.text)

    return result.model_dump()



def main():

    create_table()

    email = input("Enter your email:\n")

    result = analyze_email(email)

    save_email(email, result)
    reply = generate_reply(email, result)

    print("\nSUGGESTED CUSTOMER REPLY")
    print("------------------------")
    print(reply)

    print("\nEMAIL ANALYSIS")
    print("----------------")

    for key, value in result.items():
        print(key.capitalize() + ":", value)

    print("\nSAVED EMAILS")
    show_emails()


if __name__ == "__main__":
    main()
