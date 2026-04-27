# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project context

Starter scaffold for a candidate exercise: a CSV Cleaner web app. The repository currently contains only a minimal FastAPI app (`main.py`) with a single index route — the upload + cleaning UI is meant to be built on top of this scaffold. Treat new work as filling in this scaffold, not reorganizing it.

## Commands

```bash
# Activate venv (Windows bash)
.venv/Scripts/activate

# Install dependencies
pip install -r requirements.txt

# Run dev server (auto-reload)
uvicorn main:app --reload
```

Server runs at http://127.0.0.1:8000.

There is no test suite, linter, or build step configured.

## Stack and integrations

- **FastAPI + Uvicorn** — web framework and ASGI server
- **Pandas** — CSV parsing/cleaning
- **python-multipart** — required for FastAPI file uploads
- **Jinja2** — server-rendered templates (no template directory exists yet; create `templates/` when adding views)
- **PyMySQL** — connects to MySQL/MariaDB served by XAMPP. Start MySQL from the XAMPP control panel before running anything that hits the DB.

## Configuration

DB credentials live in `.env` (gitignored), seeded from `.env.example`. Variables: `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DB`. Default DB name is `csv_cleaner`. The scaffold does not yet load `.env` — code that needs these vars must read them (e.g. via `os.environ` or `python-dotenv`).

Uploaded files are expected to land in `uploads/` (gitignored) — directory does not exist yet, create it on first upload.
