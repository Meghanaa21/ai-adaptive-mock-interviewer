from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import auth as auth_router
from app.api.routes import users as users_router
from app.core.config import settings

app = FastAPI(
    title=settings.APP_TITLE,
    version=settings.APP_VERSION,
)

# ── CORS ──────────────────────────────────────────────────────────────────────
# Allow the Vite dev server (localhost:5173) to call the API during development.
# In production this list should be replaced with the real frontend origin.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────────────────────────
app.include_router(auth_router.router)
app.include_router(users_router.router)


# ── Health check ──────────────────────────────────────────────────────────────
@app.get("/")
def root():
    return {"message": f"{settings.APP_TITLE} API is running!"}