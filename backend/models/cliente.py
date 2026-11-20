from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Numeric, DateTime, ForeignKey, Column


class Cliente(Base):
    __tablename__ = "Cliente"

    id_usuario = Column(String(30), ForeignKey("Usuario.id_usuario"), primary_key=True, ondelate="CASCADE")
    ciudad_usuario = Column(String(30), nullable=False)
    barrio_usuario = Column(String(30), nullable=False)
    direccion_usuario = Column(String(60), nullable= False)

    venta = relationship("Venta", back_populates="cliente")