from fastapi import FastAPI
from app.services.installer_service import install_app, list_apps

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Backend do Instalador funcionando!"}

@app.get("/apps")
def get_apps():
    return list_apps()

@app.post("/apps/install/{app_name}")
def post_install_app(app_name: str):
    return install_app(app_name)
