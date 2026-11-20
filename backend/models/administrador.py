from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Numeric, DateTime, ForeignKey, Column


class Administrador(Base):
    __tablename__ = "Administrador"

    id_usuario = Column(String(30), ForeignKey("Usuario.id_usuario"), primary_key = True, Ondelate = "CASCADE")
    usuario_admin = Column(String(30), nullable= False)
    contrasena_hash = Column(String(20), nullable=False)
    estado_admin = Column(Enum("activo", "suspendido"), nullable=False)

    venta = relationship("Venta", back_populates="administrador")
    