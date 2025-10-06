from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    usuarioid = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    apellido = Column(String)
    dni = Column(String)

    datos = relationship("Dato", back_populates="usuario")

    def __repr__(self):
        return f"<Usuario id={self.usuarioid} nombre={self.nombre} apellido={self.apellido}>"
