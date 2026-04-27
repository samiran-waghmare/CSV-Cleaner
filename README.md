# CSV Cleaner

Starter environment for the candidate exercise.

## Setup

```bash
.venv/Scripts/activate         # Windows (bash)
# .venv\Scripts\activate.bat   # Windows (cmd)
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

Visit http://127.0.0.1:8000

## Stack

- FastAPI + Uvicorn
- Pandas
- python-multipart (file uploads)
- PyMySQL (XAMPP MySQL/MariaDB driver)
- Jinja2 (templates)

## MySQL

Start MySQL via the XAMPP control panel. Copy `.env.example` to `.env` and fill in credentials.
