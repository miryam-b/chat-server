# Chat Server

שרת FastAPI ששולח הודעה למודל של OpenAI ומחזיר תשובה.

## התקנה
1. להתקין uv
2. להריץ: `uv sync`
3. ליצור קובץ `.env` לפי `.env.example` ולהכניס מפתח

## הרצה
```
uv run fastapi dev main.py
```
אם פורט 8000 תפוס, להוסיף `--port 8001`.

תיעוד והתנסות: http://127.0.0.1:8000/docs

## נקודות קצה
- `GET /models`: מחזירה את רשימת המודלים
- `POST /chat`: מקבלת `model` ו-`message` ומחזירה תשובה (ללא היסטוריה)