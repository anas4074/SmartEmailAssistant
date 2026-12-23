
from rules import classify_email

email1 = "My payment was deducted twice."
email2 = "What are your business hours?"
email3 = "I need help with something unusual."

print(classify_email(email1))
print(classify_email(email2))
print(classify_email(email3))
