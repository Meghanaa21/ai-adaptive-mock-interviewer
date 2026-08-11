from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool

from alembic import context

# ── Alembic config object ──────────────────────────────────────────────────
config = context.config

# Set up Python logging from alembic.ini
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ── Project imports ────────────────────────────────────────────────────────
# Import settings first so DATABASE_URL is available.
from app.core.config import settings  # noqa: E402

# Override the sqlalchemy.url in the alembic config so that credentials
# come from the environment rather than alembic.ini.
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# Import Base so that autogenerate can detect model changes.
# All model files must be imported (directly or transitively through Base)
# before autogenerate can see them.  As models are added in later tasks,
# they should be imported here so Alembic can diff the schema.
from app.database.base import Base  # noqa: E402

# ── Model imports (add each new model here as it is created) ──────────────
# Importing the module is enough — SQLAlchemy registers the table with Base
# automatically when the class is defined.
from app.models.user import User  # noqa: F401, E402

# Expose metadata to Alembic for autogenerate support.
target_metadata = Base.metadata


# ── Offline migration (no live DB connection) ──────────────────────────────
def run_migrations_offline() -> None:
    """
    Run migrations in 'offline' mode — generates SQL without connecting.

    Useful for reviewing what SQL will be run before applying it.
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


# ── Online migration (live DB connection) ──────────────────────────────────
def run_migrations_online() -> None:
    """
    Run migrations in 'online' mode — applies changes directly to the database.
    Uses NullPool so Alembic does not hold idle connections.
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
