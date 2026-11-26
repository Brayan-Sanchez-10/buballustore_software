from typing import TYPE_CHECKING

from database.db import Base
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy import ForeignKey

if TYPE_CHECKING:
    from models.venta import Venta
    from models.usuario import Usuario
    from models.direccion import Direccion


class Cliente(Base):
    __tablename__ = "cliente"

    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuario.id_usuario"), primary_key= True)

    ventas : Mapped[list["Venta"]] = relationship(back_populates= "cliente")
    usuario : Mapped["Usuario"] = relationship(back_populates="cliente")
    direcciones : Mapped[list["Direccion"]] = relationship(back_populates="cliente")
    