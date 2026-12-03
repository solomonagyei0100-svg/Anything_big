# Soulmate Compass

A static HTML frontend connected to a FastAPI compatibility backend.

**Important:** This app compares a few self-reported preferences. It is a conversation starter, not a scientific test or a prediction of relationship success.

## Repository files

- `index.html` — frontend, including the existing quiz and a two-person API comparison form
- `main.py` — FastAPI backend
- `requirements.txt` — Python dependencies

## Run locally

1. Install Python 3.10 or newer.
2. In a terminal opened in this repository, install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the backend:

   ```bash
   uvicorn main:app --reload
   ```

4. Open the interactive API docs at http://127.0.0.1:8000/docs.
5. Open `index.html` in a browser. In “Compare two people's answers”, keep the Backend URL as `http://127.0.0.1:8000`, click **Test connection**, then submit the two profiles.

Alternatively, serve the frontend with `python -m http.server 5500` and visit http://127.0.0.1:5500.

## Deploy online

GitHub stores the code but does not run the Python API. Deploy `main.py` as a Python web service (for example, on Render) with this start command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Then enter the deployed API's HTTPS URL in the frontend's **Backend URL** field. For production, restrict CORS in `main.py` to the exact frontend origin rather than allowing all origins.

## API endpoints

- `GET /` — welcome message
- `GET /health` — health check
- `GET /questions` — valid questionnaire choices
- `POST /compatibility` — compare two profiles

## Privacy

The backend does not store submitted names or answers. Do not submit sensitive personal information. If you add accounts or storage later, obtain consent and add appropriate security and privacy protections.
