from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Dato(Base):
    __tablename__ = "datos"

    datosid = Column(Integer, primary_key=True, index=True)
    fecha = Column(Date)
    obersevacion = Column(String)  # así está en tu DB (con 'b')

    usuarioid = Column(Integer, ForeignKey("usuarios.usuarioid"), nullable=False, index=True)
    tipodatoid = Column(Integer, ForeignKey("tipodato.tipodatoid"), nullable=False, index=True)

    usuario = relationship("Usuario", back_populates="datos")
    tipo_dato = relationship("TipoDato", back_populates="datos")

    def __repr__(self):
        return f"<Dato id={self.datosid} fecha={self.fecha}>"
