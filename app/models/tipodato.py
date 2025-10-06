from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database import Base


class TipoDato(Base):
    __tablename__ = "tipodato"

    tipodatoid = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)

    datos = relationship("Dato", back_populates="tipo_dato")

    def __repr__(self):
        return f"<TipoDato id={self.tipodatoid} nombre={self.nombre}>"
