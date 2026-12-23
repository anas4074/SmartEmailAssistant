
from reply import generate_reply

email = "My payment was deducted twice. Please help."

analysis = {
    "category": "Billing",
    "priority": "High",
    "summary": "Customer reports duplicate payment."
}

reply = generate_reply(email, analysis)

print("\nSUGGESTED CUSTOMER REPLY")
print("------------------------")
print(reply)
