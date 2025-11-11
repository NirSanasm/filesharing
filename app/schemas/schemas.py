from pydantic import BaseModel




class FileOut(BaseModel):
    file_stored_name : str
    original_name : str
    file_id : int
    