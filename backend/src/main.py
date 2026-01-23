from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from src.core.logging import logger
from src.auth.router import router as auth_router
from src.users.router import router as users_router
from src.admin.router import router as admin_router
from src.mcqs.router import router as mcqs_router
from src.performance.router import router as performance_router
from src.core.exceptions import global_exception_handler, http_exception_handler 

app = FastAPI(
    title="E-Learning MCQ Platform",
    description="Simple MCQ based learning platform with user progress tracking",
    version="0.1.0"
)

# CORS – change origins in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(users_router, prefix="/users", tags=["users"])
app.include_router(admin_router, prefix="/admin", tags=["admin"])
app.include_router(mcqs_router, prefix="/mcqs", tags=["mcqs"])
app.include_router(performance_router, prefix="/performance", tags=["performance"])
app.add_exception_handler(Exception, global_exception_handler)
app.add_exception_handler(HTTPException, http_exception_handler)

@app.get("/", tags=["health"])
async def root():
    return {"status": "ok", "message": "Backend is running"}

@app.on_event("startup")
async def startup():
    logger.info("🚀 E-Learning backend started")