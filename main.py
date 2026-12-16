from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, documents
from app.core.config import settings
from app.database.session import Base, engine
from app.models import tables  # noqa: F401  (registers the tables)

@asynccontextmanager
async def lifespan(_):
    Base.metadata.create_all(engine)
    yield

app = FastAPI(title="Document Intelligence AI", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins.split(","),
                   allow_methods=["GET", "POST", "DELETE"],
                   allow_headers=["Authorization", "Content-Type"])
app.include_router(auth.router)
app.include_router(documents.router)

@app.get("/api/health")
def health():
    return {"status": "ok", "gemini_configured": bool(settings.gemini_api_key)}
