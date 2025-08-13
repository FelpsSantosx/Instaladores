import subprocess
from app.config import APPS

def list_apps():
    return {"available_apps": APPS}

def is_installed(app_name):
    try:
        result = subprocess.check_output(["winget", "list"], text=True)
        return APPS[app_name].lower() in result.lower()
    except:
        return False


def install_app(app_name: str):
    if app_name not in APPS:
        return {"status": "error", "message": "App não encontrado"}

    # Verifica se já está instalado
    if is_installed(app_name):
        return {"status": "already_installed", "app": app_name}

    try:
        subprocess.run(["winget", "install", "--id", APPS[app_name], "-e", "--silent"], check=True)
        return {"status": "success", "app": app_name}
    except Exception as e:
        return {"status": "error", "app": app_name, "message": str(e)}

