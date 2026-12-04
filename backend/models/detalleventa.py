from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.variante import Variante
    from models.venta import Venta


class DetalleVenta(Base):
    __tablename__ = "detalleventa"
    __table_args__ = (
        CheckConstraint("cantidad > 0", name="ck_detalleventa_cantidad"),
        CheckConstraint("precio_unitario >= 0 AND costo_unitario >= 0", name="ck_detalleventa_valores"),
    )

    id_detalle: Mapped[int] = mapped_column(primary_key=True)
    id_venta: Mapped[int] = mapped_column(ForeignKey("venta.id_venta"))
    id_variante: Mapped[int] = mapped_column(ForeignKey("variante.id_variante"))
    cantidad: Mapped[int]
    precio_unitario: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    costo_unitario: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 2))

    venta: Mapped["Venta"] = relationship(back_populates="detalles")
    variante: Mapped["Variante"] = relationship(back_populates="detalles")
