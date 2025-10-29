# Póker Simplificado - Página Web Promocional (FastAPI)

Proyecto web desarrollado con **FastAPI** para promocionar el juego “Póker Simplificado”.  
Incluye endpoints REST y vistas HTML que muestran información, video, registro y guía de uso.

---

## 🚀 Características
- Endpoint de **registro** (`/api/register`)
- Página de **Términos y Condiciones** (`/terms`)
- Página con **video promocional** (`/video`)
- Página con **instrucciones de instalación** (`/install`)
- Página con **instrucciones de uso** (`/usage`)
- Documentación interactiva: [`/docs`](http://127.0.0.1:8000/docs)

---

## 🧩 Requisitos
- Python 3.10 o superior
- FastAPI, Uvicorn, Jinja2

---

## 🛠 Instalación

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt