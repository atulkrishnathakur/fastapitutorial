from fastapi.staticfiles import StaticFiles
from app.config.constants import UPLOAD_DIRECTORY

def mount_uploaded_files(app):
    app.mount("/images", StaticFiles(directory=UPLOAD_DIRECTORY), name="uploads")