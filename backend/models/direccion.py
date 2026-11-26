from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.cliente import Cliente
    from models.venta import Venta


class Direccion(Base):
    __tablename__ = "direccion"

    id_direccion: Mapped[int] = mapped_column(primary_key=True)
    id_cliente: Mapped[int] = mapped_column(ForeignKey("cliente.id_usuario"))
    ciudad: Mapped[str] = mapped_column(String(50))
    barrio: Mapped[str] = mapped_column(String(50))
    direccion_datos: Mapped[str] = mapped_column(String(100))
    es_principal: Mapped[bool] = mapped_column(default=False)

    cliente: Mapped["Cliente"] = relationship(back_populates="direcciones")
    ventas: Mapped[list["Venta"]] = relationship(back_populates="direccion_envio")