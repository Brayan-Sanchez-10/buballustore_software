from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.categoria import Categoria
    from models.variante import Variante


class Producto(Base):
    __tablename__ = "producto"
    __table_args__ = (
        CheckConstraint("precio_compra >= 0 AND precio_base >= 0", name="ck_producto_precios"),
    )

    id_producto: Mapped[int] = mapped_column(primary_key=True)
    id_categoria: Mapped[int] = mapped_column(ForeignKey("categoria.id_categoria"))
    nombre: Mapped[str] = mapped_column(String(100))
    marca: Mapped[str] = mapped_column(String(30))
    precio_compra: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    precio_base: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    activo: Mapped[bool] = mapped_column(default=True)

    variantes: Mapped[list["Variante"]] = relationship(back_populates="producto")
    categoria: Mapped["Categoria"] = relationship(back_populates="productos")
