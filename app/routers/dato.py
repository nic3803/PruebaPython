# app/routers/usuario.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/Todo")
def ObtenerTodos():
    return [{"id": 1, "nombre": "Nico"}, {"id": 2, "nombre": "Pablo"}]

@router.get("/ObtenerUno")
def ObtenerUno():
    return [{"id": 1, "nombre": "Nico"}]
