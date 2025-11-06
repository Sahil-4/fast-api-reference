import os
from fastapi import UploadFile, HTTPException

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


class FileService:
    async def save(self, file: UploadFile):
        filepath = f"{UPLOAD_DIR}/{file.filename}"
        with open(filepath, "wb") as buffer:
            while chunk := await file.read(1024 * 1024):
                buffer.write(chunk)
        return filepath

    def get(self, filename: str):
        path = f"{UPLOAD_DIR}/{filename}"
        if not os.path.exists(path):
            raise HTTPException(404, "File not found")
        return path


file_service = FileService()


def get_file_service():
    return file_service
