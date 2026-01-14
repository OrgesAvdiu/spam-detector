# FastAPI + Next.js Spam Detector

## Backend (FastAPI)
- Go to `backend` folder
- Install dependencies: `pip install -r requirements.txt`
- Run server: `uvicorn main:app --reload --host 0.0.0.0 --port 8000`

## Frontend (Next.js)
- Go to `frontend` folder
- Install dependencies: `npm install`
- Run dev server: `npm run dev`

## Usage
- Open http://localhost:3000
- Type a message and submit to check for spam

---

- Backend API: POST http://localhost:8000/api/detect_spam
  - Body: `{ "message": "your text" }`
  - Response: `{ "classification": "Spam|Not Spam", "explanation": "..." }`
