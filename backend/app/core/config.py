import os

from dotenv import load_dotenv

# Load .env from the project root (two levels above this file: app/core/ → app/ → backend/)
# python-dotenv is already installed; this is a no-op if the vars are already in the environment.
load_dotenv()


class Settings:
    """
    Central application configuration.

    All values are read from environment variables.
    Secrets must never be hardcoded here — use the .env file (gitignored).
    """

    # ── Database ──────────────────────────────────────────────────────────────
    DATABASE_URL: str

    # ── JWT / Auth ────────────────────────────────────────────────────────────
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # ── Application ───────────────────────────────────────────────────────────
    APP_TITLE: str = "AI Adaptive Mock Interviewer"
    APP_VERSION: str = "0.1.0"

    def __init__(self) -> None:
        database_url = os.getenv("DATABASE_URL")
        if not database_url:
            raise ValueError(
                "DATABASE_URL is not set. "
                "Add it to your .env file or environment before starting the server."
            )
        self.DATABASE_URL = database_url

        secret_key = os.getenv("SECRET_KEY")
        if not secret_key:
            raise ValueError(
                "SECRET_KEY is not set. "
                "Add a strong random secret to your .env file."
            )
        self.SECRET_KEY = secret_key

        expire = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
        if expire is not None:
            try:
                self.ACCESS_TOKEN_EXPIRE_MINUTES = int(expire)
            except ValueError:
                raise ValueError(
                    f"ACCESS_TOKEN_EXPIRE_MINUTES must be an integer, got: {expire!r}"
                )

        algorithm = os.getenv("ALGORITHM")
        if algorithm:
            self.ALGORITHM = algorithm


# Single shared instance — import this everywhere instead of reading os.getenv directly.
settings = Settings()
