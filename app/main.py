from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from app.logging_config import logger
from app.database import init_db
from app.routers import contact, health, metrics
from pathlib import Path

@asynccontextmanager
async def lifespan(app: FastAPI):
    Path("logs").mkdir(exist_ok=True)
    Path("data").mkdir(exist_ok=True)
    await init_db()
    logger.info("✅ Приложение запущено")
    yield
    logger.info("🛑 Приложение остановлено")

app = FastAPI(
    title="Developer Landing API",
    description="Бэкенд с AI-интеграцией, базой данных и фронтендом",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Необработанная ошибка: {exc}", exc_info=True)
    return JSONResponse(status_code=500, content={"detail": "Внутренняя ошибка сервера"})

app.include_router(contact.router, prefix="/api", tags=["Обратная связь"])
app.include_router(health.router, prefix="/api", tags=["Служебные"])
app.include_router(metrics.router, prefix="/api", tags=["Служебные"])

app.mount("/static", StaticFiles(directory="static", html=True), name="static")

@app.get("/", include_in_schema=False)
async def root():
    return FileResponse("static/index.html")