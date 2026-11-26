from typing import TYPE_CHECKING, Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.compra import Compra
    from models.gasto import Gasto


class Proveedor(Base):
    __tablename__ = "proveedor"

    id_proveedor: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100))
    nit: Mapped[Optional[str]] = mapped_column(String(20), unique=True)
    telefono: Mapped[Optional[str]] = mapped_column(String(30))
    email: Mapped[Optional[str]] = mapped_column(String(50))
    activo: Mapped[bool] = mapped_column(default=True)

    gastos: Mapped[list["Gasto"]] = relationship(back_populates="proveedor")
    compras: Mapped[list["Compra"]] = relationship(back_populates="proveedor")