# Customer App (Backend + Frontend Test Project)

This project is a full-stack application consisting of:

- Backend: FastAPI (Python)
- Database: SQLite
- Frontend: Next.js (TypeScript)
- Features: CSV import, REST API, pagination, search, responsive UI

---

# 🚀 Features

## Backend
- Import customers from CSV file
- REST API with pagination
- Global search across multiple fields
- SQLite database (auto-generated)
- Input validation and safe query handling

## Frontend
- Next.js (TypeScript)
- Responsive table UI
- Search customers dynamically
- Pagination (Prev / Next)
- Async data fetching

---

# 🧱 Tech Stack

- Python 3.10+
- FastAPI
- SQLAlchemy
- SQLite
- Next.js 14+
- TypeScript
- Tailwind CSS

---

# 📁 Project Structure
customer-app/
│
├── backend/
│ ├── main.py
│ ├── models.py
│ ├── database.py
│ ├── import_csv.py
│ └── customers.db (auto-generated)
│
├── data/
│ └── customers.csv
│
├── frontend/
│ └── (Next.js app)
│
└── README.md


---

# ⚙️ Setup Instructions

## 1. Backend Setup

### Install dependencies and Run the API - http://127.0.0.1:8000/docs
```bash
cd backend
python -m venv venv
venv\Scripts\activate   # Windows
pip install fastapi uvicorn sqlalchemy
uvicorn main:app --reload
```

## 2. Frontend Setup

### Install dependencies and Run the Web App - http://localhost:3000
```bash
cd frontend
npm install
npm run dev
```