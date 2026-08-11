from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title=settings.APP_TITLE,
    version=settings.APP_VERSION,
)


@app.get("/")
def root():
    return {"message": f"{settings.APP_TITLE} API is running!"}