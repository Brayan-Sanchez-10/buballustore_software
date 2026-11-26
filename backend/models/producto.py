from database.db import Base

from decimal import Decimal

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship


if TYPE_CHECKING:
    from models.variante import Variante
    from models.categoria import Categoria


class Producto(Base):
    __tablename__ = "producto"

    id_producto: Mapped[int] = mapped_column(primary_key= True)
    id_categoria: Mapped[int] = mapped_column(ForeignKey("categoria.id_categoria"))
    nombre: Mapped[str] = mapped_column(String(100))
    marca: Mapped[str] = mapped_column(String(30))
    precio_base: Mapped[Decimal] = mapped_column(Numeric(12,2))
    activo: Mapped[bool] = mapped_column(default= True)


    variantes: Mapped[list["Variante"]] = relationship(back_populates="producto")
    categoria: Mapped["Categoria"] = relationship(back_populates="productos")