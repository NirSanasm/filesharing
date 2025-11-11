from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database.session import engine, Base
from app.routes import files

app = FastAPI(title="File Sharing Service")

@asynccontextmanager
async def lifespan(app):
    # Startup: Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Database tables created!")
    yield
    # Shutdown
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

app.include_router(files.router)



