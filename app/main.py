from datetime import datetime
from typing import List

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr, constr
from starlette.templating import Jinja2Templates

app = FastAPI(title="Póker Simplificado - Promo API")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# --- Models (registro) ---
class RegisterIn(BaseModel):
    username: constr(min_length=3, max_length=20) # type: ignore
    email: EmailStr
    password: constr(min_length=6, max_length=64) # type: ignore

class RegisterOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    created_at: datetime

# almacén en memoria (demo)
DB: List[RegisterOut] = []
_next_id = 1

# --- Home / landing ---
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# --- Endpoint de registro ---
@app.post("/api/register", response_model=RegisterOut, tags=["Registro"])
async def register(user: RegisterIn):
    global _next_id
    item = RegisterOut(
        id=_next_id,
        username=user.username,
        email=user.email,
        created_at=datetime.utcnow()
    )
    DB.append(item)
    _next_id += 1
    return item

# --- Endpoint Términos y Condiciones ---
@app.get("/terms", response_class=HTMLResponse, tags=["Términos"])
async def terms(request: Request):
    return templates.TemplateResponse("terms.html", {"request": request})

# --- Endpoint con el video ---
@app.get("/video", response_class=HTMLResponse, tags=["Video"])
async def video_page(request: Request):
    # Muestra una página con <video> que lee de /static/video/promo.mp4
    return templates.TemplateResponse("video.html", {"request": request})

# (opcional) servir el archivo de video directamente por API
@app.get("/api/video", tags=["Video"])
async def video_file():
    video_path = "app/static/video/promo.mp4"
    return FileResponse(video_path, media_type="video/mp4", filename="promo.mp4")

# --- Endpoint instrucciones de instalación ---
@app.get("/install", response_class=HTMLResponse, tags=["Instalación"])
async def install(request: Request):
    return templates.TemplateResponse("install.html", {"request": request})

# --- Endpoint instrucciones de uso ---
@app.get("/usage", response_class=HTMLResponse, tags=["Uso"])
async def usage(request: Request):
    return templates.TemplateResponse("usage.html", {"request": request})

# (opcional) redirige /docs a la documentación interactiva
@app.get("/api", include_in_schema=False)
async def api_docs_redirect():
    return RedirectResponse(url="/docs")
