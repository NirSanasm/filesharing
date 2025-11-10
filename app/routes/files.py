from fastapi import Depends, APIRouter
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.database.session import get_db
from app.database.models import File

router = APIRouter()

@router.get("/files")
async def list_files(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(File))
    files = result.scalars().all()
    return files
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_file(file: UploadFile, db: AsyncSession = Depends(get_db)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    # ✅ Save file asynchronously
    async with aiofiles.open(file_path, "wb") as out_file:
        content = await file.read()
        await out_file.write(content)

    new_file = File(filename=file.filename, filepath=file_path)
    db.add(new_file)
    await db.commit()
    await db.refresh(new_file)

    return {"message": "File uploaded", "file": new_file.filename}