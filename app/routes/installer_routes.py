from fastapi import APIRouter
from ..services.installer_service import install_app, list_apps

router = APIRouter()

@router.get("/")
def get_apps():
    return list_apps()

@router.post("/install/{app_name}")
def install(app_name: str):
    return install_app(app_name)
