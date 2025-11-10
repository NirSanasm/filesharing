from fastapi import FastAPI
from app.routes import files

app = FastAPI(title="File Sharing Service")

app.include_router(files.router)



@app.get("/")
def home():
    return {"message": "Welcome to the File Sharing API"}
