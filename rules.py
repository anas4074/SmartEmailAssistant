
def classify_email(email):

    email = email.lower()

    if "charged twice" in email or "deducted twice" in email or "double payment" in email:
        return {
            "category": "Billing",
            "priority": "High",
            "summary": "Customer reports a duplicate payment.",
            "request": "Customer wants help resolving the duplicate payment."
        }

    if "refund" in email or "payment failed" in email:
        return {
            "category": "Billing",
            "priority": "High",
            "summary": "Customer has a payment or refund issue.",
            "request": "Customer wants help with their payment."
        }

    if "business hours" in email or "opening time" in email or "delivery timings" in email:
        return {
            "category": "Inquiry",
            "priority": "Medium",
            "summary": "Customer is asking for business or delivery timings.",
            "request": "Customer wants information about timings."
        }

    if "thank you" in email or "great service" in email:
        return {
            "category": "Feedback",
            "priority": "Low",
            "summary": "Customer has shared positive feedback.",
            "request": "Customer is expressing appreciation."
        }

    if "wrong product" in email or "very bad" in email or "poor service" in email:
        return {
            "category": "Complaint",
            "priority": "High",
            "summary": "Customer has reported a service or product issue.",
            "request": "Customer wants help resolving the complaint."
        }

    if "free prize" in email or "click here to win" in email:
        return {
            "category": "Spam",
            "priority": "Low",
            "summary": "Email contains potentially suspicious promotional content.",
            "request": "No genuine customer request identified."
        }

    return None
