import enum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.pago import Pago
    from models.usuario import Usuario
    from models.venta import Venta
    from models.gasto import Gasto
    from models.compra import Compra


class Cargo(enum.Enum):
    jefe = "jefe"
    empleado = "empleado"


class Administrador(Base):
    __tablename__ = "administrador"

    id_usuario: Mapped[int] = mapped_column(
        ForeignKey("usuario.id_usuario"), primary_key=True
    )
    cargo: Mapped[Cargo] = mapped_column(Enum(Cargo), default=Cargo.empleado)

    usuario: Mapped["Usuario"] = relationship(back_populates="administrador")
    ventas: Mapped[list["Venta"]] = relationship(back_populates="administrador")
    pagos: Mapped[list["Pago"]] = relationship(back_populates="administrador")
    gastos: Mapped[list["Gasto"]] = relationship(back_populates="administrador")
    compras: Mapped[list["Compra"]] = relationship(back_populates="administrador")