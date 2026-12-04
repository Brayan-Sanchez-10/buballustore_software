import enum
from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CheckConstraint, DateTime, Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from models.enums import Canal
from models.utils import utcnow

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.cliente import Cliente


class Rol(enum.Enum):
    administrador = "administrador"
    cliente = "cliente"


class Usuario(Base):
    __tablename__ = "usuario"
    __table_args__ = (
        CheckConstraint(
            "(rol = 'cliente' AND canal_registro = 'tienda') "
            "OR (email IS NOT NULL AND contrasena_hash IS NOT NULL)",
            name="ck_usuario_credenciales",
        ),
    )

    id_usuario: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    email: Mapped[Optional[str]] = mapped_column(String(255), unique=True)
    telefono: Mapped[str] = mapped_column(String(30))
    documento: Mapped[str] = mapped_column(String(20), unique=True)
    contrasena_hash: Mapped[Optional[str]] = mapped_column(String(255))
    rol: Mapped[Rol] = mapped_column(Enum(Rol))
    canal_registro: Mapped[Canal] = mapped_column(Enum(Canal))
    activo: Mapped[bool] = mapped_column(default=True)
    fecha_creacion: Mapped[datetime] = mapped_column(DateTime, default=utcnow)

    administrador: Mapped[Optional["Administrador"]] = relationship(back_populates="usuario")
    cliente: Mapped[Optional["Cliente"]] = relationship(back_populates="usuario")
