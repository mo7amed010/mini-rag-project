from fastapi import APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse
from helpers.config import get_settings, Settings
from controllers import DataController, ProjectController
import logging
import aiofiles
from models.enums.ResponseEnums import ResponseSignals

logger = logging.getLogger('uvicorn.error')

data_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1", "data"]
)

@data_router.post("/upload/{project_id}")
async def upload(project_id: str, file:UploadFile ,app_setting:Settings = Depends(get_settings) ):
    data_controller = DataController()
    is_valid , signal = data_controller.validate_uploaded_file(file)

    if not is_valid:
        return JSONResponse(
        content={"signal" : signal},
        status_code=status.HTTP_400_BAD_REQUEST)

    file_path, file_id = data_controller.generate_unique_file_path(file.filename, project_id=project_id)

    try:
        async with aiofiles.open(file_path, 'wb') as f:
            while chunk := await file.read(app_setting.FILE_DEFAULT_CHUNK_SIZE):
                await f.write(chunk)
    except Exception as e:
        logger.error(f"Error while uploading file {e}")
        return JSONResponse(
            content={"signal" : ResponseSignals.FILE_UPLOAD_FAILED.value},
            status_code=status.HTTP_400_BAD_REQUEST)


    return JSONResponse(
            content={"signal" : ResponseSignals.FILE_UPLOAD_SUCCESS.value,
                     "file_id" : file_id}
        )

