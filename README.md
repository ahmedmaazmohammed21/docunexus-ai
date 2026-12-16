# Document Intelligence AI (stage 1: auth and foundation)

## Run on Windows (PowerShell)
    copy .env.example .env
    python -c "import secrets; print(secrets.token_urlsafe(48))"   # paste as SECRET_KEY in .env
    cd backend; py -m venv .venv; .venv\Scripts\activate
    pip install -r requirements.txt
    pytest
    uvicorn main:app --reload
    # second terminal
    cd frontend; npm install; npm run dev

API docs: http://localhost:8000/docs

## Architecture
    React -> FastAPI routes -> services -> SQLAlchemy/SQLite
                                  |-> (planned) files, embeddings, Gemini

## Security so far
Argon2 password hashes, 30 minute JWTs revoked on logout, auth rate limit, CORS allow-list, failed-login events.
Not production ready: registration reveals that an email is taken (409), and the rate limit is per process.

## Roadmap
2. Upload, validation, extraction, chunking, ownership tests
3. Embeddings (Gemini, replaceable), search
4. Grounded Q&A with citations, summaries, prompt-injection tests
5. Remaining pages, themes, security report
