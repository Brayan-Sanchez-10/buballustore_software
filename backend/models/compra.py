import enum
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CheckConstraint, Date, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from models.enums import MetodoPago

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.detallecompra import DetalleCompra
    from models.proveedor import Proveedor


class EstadoCompra(enum.Enum):
    pendiente = "pendiente"
    pagada = "pagada"
    cancelada = "cancelada"


class Compra(Base):
    __tablename__ = "compra"
    __table_args__ = (
        CheckConstraint("total >= 0", name="ck_compra_total"),
        CheckConstraint(
            "estado_compra <> 'pagada' OR (fecha_pago IS NOT NULL AND metodo_pago IS NOT NULL)",
            name="ck_compra_pagada",
        ),
    )

    id_compra: Mapped[int] = mapped_column(primary_key=True)
    id_proveedor: Mapped[int] = mapped_column(ForeignKey("proveedor.id_proveedor"))
    id_administrador: Mapped[int] = mapped_column(ForeignKey("administrador.id_usuario"))
    fecha: Mapped[date] = mapped_column(Date, default=date.today)
    total: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    estado_compra: Mapped[EstadoCompra] = mapped_column(Enum(EstadoCompra), default=EstadoCompra.pendiente)
    fecha_pago: Mapped[Optional[date]] = mapped_column(Date)
    metodo_pago: Mapped[Optional[MetodoPago]] = mapped_column(Enum(MetodoPago))

    proveedor: Mapped["Proveedor"] = relationship(back_populates="compras")
    administrador: Mapped["Administrador"] = relationship(back_populates="compras")
    detalles: Mapped[list["DetalleCompra"]] = relationship(back_populates="compra")
