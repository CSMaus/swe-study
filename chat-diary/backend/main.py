import asyncio
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.ai import router as ai_router
from app.api.backup import router as backup_router
from app.api.chats import router as chats_router
from app.api.messages import router as messages_router
from app.api.settings import router as settings_router
from app.core.config import settings
from app.services.backup import run_loop


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    task = asyncio.create_task(run_loop())
    yield
    task.cancel()


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.api.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(LookupError)
async def not_found(request: Request, exc: LookupError) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


app.include_router(chats_router)
app.include_router(messages_router)
app.include_router(settings_router)
app.include_router(ai_router)
app.include_router(backup_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
