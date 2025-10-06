# app/main.py
from fastapi import FastAPI
from app.routers import usuario, dato  # <- ojo con el nombre

app = FastAPI()

app.include_router(usuario.router, prefix="/users", tags=["Usuarios"])
app.include_router(dato.router, prefix="/dato",tags=["Datos"])


@app.get("/")
def root():
    return {"msg": "API funcionando 🚀"}
