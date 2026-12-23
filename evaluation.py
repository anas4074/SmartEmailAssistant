
from main import analyze_email

test_emails = [
    ("My payment was deducted twice", "Billing"),
    ("I want a refund for my order", "Billing"),
    ("When do you open on Sundays?", "Inquiry"),
    ("What are your delivery timings?", "Inquiry"),
    ("Thank you for your help", "Feedback"),
    ("Your service is very bad", "Complaint"),
    ("I received the wrong product", "Complaint"),
    ("You have won a free prize, click here", "Spam")
]

categories = ["Billing", "Inquiry", "Feedback", "Complaint", "Spam"]

correct = 0
failed = 0

category_total = {}
category_correct = {}

for category in categories:
    category_total[category] = 0
    category_correct[category] = 0

for email, expected in test_emails:

    category_total[expected] += 1

    try:
        result = analyze_email(email)
        predicted = result["category"]

        print("\nEmail:", email)
        print("Expected:", expected)
        print("Predicted:", predicted)

        if predicted == expected:
            correct += 1
            category_correct[expected] += 1

    except Exception as e:
        failed += 1
        print("\nAPI Error:", e)

successful = len(test_emails) - failed

print("\nEVALUATION RESULTS")
print("------------------")
print("Correct:", correct)
print("Failed:", failed)
print("Total:", len(test_emails))

if successful > 0:
    accuracy = (correct / successful) * 100
    print("Accuracy:", round(accuracy, 2), "%")

print("\nCATEGORY-WISE ACCURACY")
print("---------------------")

for category in categories:

    total = category_total[category]
    right = category_correct[category]

    if total > 0:
        accuracy = (right / total) * 100
        print(category + ":", round(accuracy, 2), "%")
