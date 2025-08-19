📒 FastAPI Notes App

A simple Notes Application built with FastAPI + JWT Authentication.
Users can register, login, and manage their personal notes securely.

🚀 Features

🔐 JWT Authentication

👤 User Register & Login

📝 Create, Read, Update, Delete Notes

🔍 Search notes by title/content

📑 Pagination support

🗄 SQLite + SQLAlchemy ORM

📂 Project Structure
fastapi_notes_app/
│── app/
│   ├── main.py              # FastAPI entry point
│   ├── database.py          # DB connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Auth helpers (JWT, hashing)
│   └── routes/
│       ├── auth_routes.py   # Auth endpoints
│       └── note_routes.py   # Notes endpoints
│
├── requirements.txt
├── README.md

⚙ Installation

Clone repo

git clone https://github.com/yourusername/fastapi_notes_app.git
cd fastapi_notes_app


Create virtual environment

python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


Install dependencies

pip install -r requirements.txt

▶ Run the App
uvicorn app.main:app --reload


App will start at: http://127.0.0.1:8000

🔑 API Endpoints
Auth

POST /auth/register → Register new user

POST /auth/login → Login & get JWT

Notes (JWT required)

POST /notes/ → Create a note

GET /notes/ → List all notes

GET /notes/{id} → Get single note

PUT /notes/{id} → Update note

DELETE /notes/{id} → Delete note

GET /notes/search?q=fastapi&skip=0&limit=10 → Search + pagination

🛠 Example Usage (cURL)
Register
curl -X POST "http://127.0.0.1:8000/auth/register" \
-H "Content-Type: application/json" \
-d '{"username": "alice", "password": "password123"}'

Login
curl -X POST "http://127.0.0.1:8000/auth/login" \
-F "username=alice" \
-F "password=password123"


Response:

{
"access_token": "your.jwt.token",
"token_type": "bearer"
}

Create Note
curl -X POST "http://127.0.0.1:8000/notes/" \
-H "Authorization: Bearer your.jwt.token" \
-H "Content-Type: application/json" \
-d '{"title": "First Note", "content": "This is my first note"}'

📖 Docs

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc

✅ Next Steps (for you)

Add tags for notes (many-to-many)

Add user profile endpoints

Deploy to Render / Railway / Docker