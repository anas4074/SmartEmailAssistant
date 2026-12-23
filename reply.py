
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

client = genai.Client(api_key=api_key)


def generate_reply(email, analysis):

    prompt = f"""
    You are a professional customer support assistant.
    Never ask for passwords, OTPs, full card numbers,
    or sensitive personal information.
    Ask only for a safe order ID or transaction reference
    if additional information is needed.
    Write a polite and helpful reply to this customer email.

    Customer Email:
    {email}

    Category:
    {analysis["category"]}

    Priority:
    {analysis["priority"]}

    Summary:
    {analysis["summary"]}

    Keep the reply short and professional.
    Do not invent order details, refunds or promises.
    """

    response = client.models.generate_content(
        model=model,
        contents=prompt
    )

    return response.text
