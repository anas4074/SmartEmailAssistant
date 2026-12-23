# Smart Email Assistant

A Python-based email assistant that automatically classifies customer emails, identifies their priority, summarizes the issue, and generates suggested replies.

## Features

- **Rule-Based Classification:** Uses Python rules for common email categories.
- **AI Classification:** Uses Google Gemini for emails that don't match predefined rules.
- **Structured Output:** Uses Pydantic to maintain consistent analysis results.
- **Email Database:** Stores analyzed emails using SQLite.
- **Reply Generation:** Generates short, professional customer support replies using Gemini.
- **REST API:** Provides endpoints using FastAPI.
- **Evaluation:** Tests classification performance using sample emails.

## Technologies Used

- Python
- Google Gemini API
- FastAPI
- Pydantic
- SQLite
- REST API

## Project Structure

```text
email_as/
│
├── main.py
├── rules.py
├── reply.py
├── database.py
├── api.py
├── evaluation.py
├── .env
├── emails.db
└── README.md
```

## How It Works

1. User provides a customer email.
2. Python rules check whether the email matches known patterns.
3. If no rule matches, Gemini AI analyzes the email.
4. Pydantic validates the structured output.
5. The analysis can be stored in SQLite.
6. Gemini generates a suggested customer support reply.

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_model_name
```

Run the command-line application:

```bash
python main.py
```

Start the FastAPI server:

```bash
python -m uvicorn api:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/analyze-email` | Analyze an email |
| POST | `/generate-reply` | Generate a suggested reply |
| GET | `/emails` | Retrieve saved emails |

## Evaluation

Tested the classifier using 8 sample emails across 5 categories.

- Correct predictions: 8
- Failed requests: 0
- Accuracy on this test set: 100%

This is a preliminary evaluation on a small sample dataset.

## Future Improvements

- Add a larger and more diverse evaluation dataset.
- Improve classification for ambiguous emails.
- Add email attachment support.
- Integrate with an actual email service.
- Add authentication and user management.