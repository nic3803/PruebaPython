from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.usuario import Usuario

router = APIRouter()

# Dependencia rápida para obtener la sesión de DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Helper mínimo para serializar el modelo a dict
def to_dict(u: Usuario):
    return {
        "usuarioid": u.usuarioid,
        "nombre": u.nombre,
        "apellido": u.apellido,
        "dni": u.dni,
    }

@router.get("/")
def listar_usuarios(db: Session = Depends(get_db)):
    usuarios = db.query(Usuario).all()
    return [to_dict(u) for u in usuarios]

@router.get("/Primero")
def listar_primero(db: Session = Depends(get_db)):
    u = db.query(Usuario).order_by(Usuario.usuarioid.asc()).first()
    return [to_dict(u)] if u else []
