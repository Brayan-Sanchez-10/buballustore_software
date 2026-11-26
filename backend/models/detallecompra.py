from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.compra import Compra
    from models.variante import Variante


class DetalleCompra(Base):
    __tablename__ = "detallecompra"

    id_detalle_compra: Mapped[int] = mapped_column(primary_key=True)
    id_compra: Mapped[int] = mapped_column(ForeignKey("compra.id_compra"))
    id_variante: Mapped[int] = mapped_column(ForeignKey("variante.id_variante"))
    cantidad: Mapped[int]
    costo_unitario: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 2))

    compra: Mapped["Compra"] = relationship(back_populates="detalles")
    variante: Mapped["Variante"] = relationship(back_populates="detalles_compra")