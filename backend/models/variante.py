from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.detallecompra import DetalleCompra
    from models.detalleventa import DetalleVenta
    from models.movimientoinventario import MovimientoInventario
    from models.producto import Producto


class Variante(Base):
    __tablename__ = "variante"
    __table_args__ = (
        UniqueConstraint("id_producto", "talla", "color", name="uq_variante_producto_talla_color"),
        CheckConstraint("stock >= 0", name="ck_variante_stock"),
    )

    id_variante: Mapped[int] = mapped_column(primary_key=True)
    id_producto: Mapped[int] = mapped_column(ForeignKey("producto.id_producto"))
    sku: Mapped[str] = mapped_column(String(30), unique=True)
    talla: Mapped[str] = mapped_column(String(9))
    color: Mapped[str] = mapped_column(String(30))
    stock: Mapped[int] = mapped_column(default=0)
    activo: Mapped[bool] = mapped_column(default=True)

    producto: Mapped["Producto"] = relationship(back_populates="variantes")
    detalles: Mapped[list["DetalleVenta"]] = relationship(back_populates="variante")
    movimientos: Mapped[list["MovimientoInventario"]] = relationship(back_populates="variante")
    detalles_compra: Mapped[list["DetalleCompra"]] = relationship(back_populates="variante")
