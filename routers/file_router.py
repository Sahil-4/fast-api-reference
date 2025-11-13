from fastapi import APIRouter, UploadFile, File, Depends
from fastapi.responses import FileResponse
from services.file_service import get_file_service, FileService
from dependencies.auth import get_token

router = APIRouter(prefix="/media", tags=["Media"])


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    token: str = Depends(get_token),
    file_service: FileService = Depends(get_file_service),
):
    path = await file_service.save(file)
    return {"message": "Saved ✅", "path": path, "token_used": token}


@router.get("/{filename}")
def get_file(
    filename: str,
    token: str = Depends(get_token),
    file_service: FileService = Depends(get_file_service),
):
    path = file_service.get(filename)
    return FileResponse(path)
