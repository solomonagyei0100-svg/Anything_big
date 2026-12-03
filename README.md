# Soulmate Compatibility API

A beginner-friendly FastAPI backend for comparing two people's relationship preferences.

**Important:** This is a fun conversation starter, not a scientific test. It cannot identify a destined soulmate or predict whether a relationship will succeed.

## Run locally

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the server:

   ```bash
   uvicorn main:app --reload
   ```

4. Open the interactive API documentation at http://127.0.0.1:8000/docs

## Endpoints

- `GET /` - welcome message
- `GET /health` - health check
- `GET /questions` - valid questionnaire options
- `POST /compatibility` - compare two profiles

## Example request for POST /compatibility

```json
{
  "person_one": {
    "name": "Alex",
    "answers": {
      "love_language": "quality_time",
      "core_value": "honesty",
      "lifestyle": "balanced",
      "priority": "personal_growth"
    }
  },
  "person_two": {
    "name": "Jordan",
    "answers": {
      "love_language": "quality_time",
      "core_value": "kindness",
      "lifestyle": "balanced",
      "priority": "personal_growth"
    }
  }
}
```

The response includes a percentage based on matching answers and lists the areas that match or differ. The percentage is only a simple comparison of the four answers.

## Privacy

This starter backend does not save profiles or answers to a database. If you later add storage, obtain clear consent, collect only necessary information, and protect personal data.
