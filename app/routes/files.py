from fastapi import Depends, APIRouter, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database.session import get_db
from app.database.models import File
import os
import aiofiles
from typing import List, Dict
from app.core.db import r

router = APIRouter()


@router.get("/files")
async def list_files(db: AsyncSession = Depends(get_db)):
    """Return a list of files as simple dicts so FastAPI can JSON-encode the response."""
    stmt = select(File)
    result = await db.execute(stmt)
    records = result.scalars().all()
    # Convert ORM objects to simple dicts (avoid returning model instances / coroutines)
    return [{"id": r.id, "filename": r.filename, "filepath": r.filepath} for r in records]


@router.get("/file/{id}")
async def get_file(id: int, db: AsyncSession = Depends(get_db)):
    """Download a file from uploads folder into user device"""

    # Check cache
    cached_item = r.get(id)

    if cached_item:
        print("cached")
        return {
            "item_id": id,
            "cached": True,
            "data": cached_item
        }

    # Query DB
    stmt = select(File).where(File.id == id)
    result = await db.execute(stmt)
    item = result.scalar_one_or_none()

    if not item:
        return {"error": "File not found"}

    # Cache the filepath
    r.set(id, item.filepath)

    return {
        "item_id": id,
        "cached": False,
        "data": item.filepath
    }



UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_file(file: UploadFile, db: AsyncSession = Depends(get_db)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # Save file asynchronously
    async with aiofiles.open(file_path, "wb") as out_file:
        content = await file.read()
        await out_file.write(content)

    new_file = File(filename=file.filename, filepath=file_path)
    db.add(new_file)
    await db.commit()
    await db.refresh(new_file)

    return {"message": "File uploaded", "file": new_file.filename}