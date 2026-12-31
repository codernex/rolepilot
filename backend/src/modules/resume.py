import io

import boto3
from fastapi import APIRouter, File, HTTPException, UploadFile, status
from helper import AuthenticatedUser

resume_router = APIRouter(tags=["Resume"], prefix="/resumes")
import os

client = boto3.client(
    service_name="s3",
    endpoint_url="https://39c3993f79d1cb0ee7d02372a4947674.r2.cloudflarestorage.com/rolepilot",
    aws_access_key_id="5c70730827d1ce2b75edb23955d567a3",
    aws_secret_access_key="bc1d7fe6b667a7baa21f1aa85096fb4d5a6f1ca1a6dfc4cef40bb50a728f0829",
    region_name="auto",
)


@resume_router.post("/")
async def upload_resume(user: AuthenticatedUser, file: UploadFile = File(...)) -> dict:
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Only pdf is allowed"
        )
    try:
        file_bytes = await file.read()

        file = client.upload_fileobj(
            io.BytesIO(file_bytes),
            os.getenv("R2_BUCKET"),
            file.filename,
            ExtraArgs={"ContentType": "application/pdf"},
        )
        print(file)
        return {"message": "file is uploading", "filename": file.filename}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"{e!s}"
        )
