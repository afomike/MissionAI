# Mission AI Assistant Backend

## Overview
This repository contains the Flask backend foundation for the Mission AI Assistant project. It includes user authentication, database models, API routes, and a production-ready folder layout.

## Folder structure

- `app.py` - Flask application entrypoint
- `config.py` - environment-aware configuration
- `requirements.txt` - Python dependencies
- `models/` - SQLAlchemy ORM models
- `routes/` - Flask blueprints and API endpoints
- `services/` - business logic and persistence helpers
- `utils/` - JWT authentication, hashing, and validation helpers
- `uploads/` - file upload storage directory
- `vector_store/` - placeholder folder for future vector database integration

## Setup

1. Create a Python environment and activate it.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and update values:
   ```bash
   cp .env.example .env
   ```
4. Configure PostgreSQL and update `DATABASE_URL`.
5. Start the app:
   ```bash
   python app.py
   ```

## Database

The application uses SQLAlchemy and expects PostgreSQL.
Update `DATABASE_URL` in `.env` with your connection string.

Recommended table names:
- `users`
- `uploaded_documents`
- `chat_history`
- `conversations`

## API endpoints

- `POST /api/auth/register` - register a new user
- `POST /api/auth/login` - authenticate and receive JWT
- `GET /api/users/me` - fetch current JWT user profile
- `GET /api/documents` - list uploaded documents for the current user
- `POST /api/documents` - upload a document or metadata
- `GET /api/conversations` - list user conversations
- `POST /api/conversations` - create a new conversation
- `GET /api/conversations/<id>/messages` - get conversation chat history
- `POST /api/conversations/<id>/messages` - add a message to a conversation

## Notes

- Authentication uses JWT tokens in the `Authorization: Bearer <token>` header.
- Passwords are hashed with Werkzeug security utilities.
- No AI logic is implemented yet; the backend is designed for easy future integration.
