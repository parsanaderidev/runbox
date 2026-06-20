# RunBox

> Minimal workspace to compose, run, and share code snapshots instantly.

A full-stack online code playground with Monaco editor, xterm terminal emulator, and Docker sandbox execution. Supports **Python, Node.js, Go, and Rust**. Built with **Next.js 14**, **FastAPI**, **Celery**, and **Tailwind CSS**.

## Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Next.js 14, React 18, TypeScript, Tailwind CSS 3 |
| **Backend** | FastAPI (Python), SQLAlchemy, PostgreSQL |
| **Task Queue** | Celery + Redis |
| **Sandbox** | Docker SDK (ephemeral containers) |
| **Editor** | Monaco Editor (VS Code engine) |
| **Terminal** | xterm.js |

## Features

- **Code Playground** — Write and run code in 4 languages with syntax highlighting
- **Docker Sandbox** — Isolated execution with resource limits
- **Terminal Output** — Full xterm.js terminal emulator in the browser
- **Project Snapshots** — Save, share, and browse curated code examples
- **Admin Dashboard** — Manage projects, runs, and users
- **Authentication** — JWT-based login

## Getting Started

```bash
git clone ...
cd runbox/runbox

# Frontend
cd apps/web && pnpm install && pnpm dev

# Backend
cd apps/api && pip install -r requirements/dev.txt && uvicorn src.main:app --reload
```

## Deployment

See `COMPLETE_DEPLOYMENT_GUIDE.md`, `QUICK_START_VERCEL.md`, and `VERCEL_DEPLOYMENT_SUMMARY.md` for full deployment instructions across Vercel, Railway, and Render.
