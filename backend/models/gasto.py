from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CheckConstraint, Date, Enum, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from models.enums import MetodoPago

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.categoriagasto import CategoriaGasto
    from models.proveedor import Proveedor


class Gasto(Base):
    __tablename__ = "gasto"
    __table_args__ = (CheckConstraint("monto > 0", name="ck_gasto_monto"),)

    id_gasto: Mapped[int] = mapped_column(primary_key=True)
    id_categoria_gasto: Mapped[int] = mapped_column(ForeignKey("categoriagasto.id_categoria_gasto"))
    id_proveedor: Mapped[Optional[int]] = mapped_column(ForeignKey("proveedor.id_proveedor"))
    id_administrador: Mapped[int] = mapped_column(ForeignKey("administrador.id_usuario"))
    descripcion: Mapped[str] = mapped_column(String(150))
    monto: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    fecha: Mapped[date] = mapped_column(Date, default=date.today)
    metodo_pago: Mapped[MetodoPago] = mapped_column(Enum(MetodoPago))

    categoria_gasto: Mapped["CategoriaGasto"] = relationship(back_populates="gastos")
    proveedor: Mapped[Optional["Proveedor"]] = relationship(back_populates="gastos")
    administrador: Mapped["Administrador"] = relationship(back_populates="gastos")
