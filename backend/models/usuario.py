import enum
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Optional

from sqlalchemy import DateTime, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.cliente import Cliente


class Rol(enum.Enum):
    administrador = "administrador"
    cliente = "cliente"


class Usuario(Base):
    __tablename__ = "usuario"

    id_usuario: Mapped[str] = mapped_column(String(40), primary_key=True)
    nombre: Mapped[str] = mapped_column(String(30))
    email: Mapped[str] = mapped_column(String(50), unique=True)
    telefono: Mapped[str] = mapped_column(String(30))
    documento: Mapped[str] = mapped_column(String(30),) #A evaluar creo que se puede sacar tabla aparte
    contrasena_hash: Mapped[str] = mapped_column(String(255))
    rol: Mapped[Rol] = mapped_column(Enum(Rol))
    activo: Mapped[bool]
    fecha_creacion: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )

    administrador: Mapped[Optional["Administrador"]] = relationship(back_populates="usuario")
    cliente: Mapped[Optional["Cliente"]] = relationship(back_populates="usuario")