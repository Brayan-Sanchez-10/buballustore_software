import enum
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from models.enums import Canal
from models.utils import utcnow

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.cliente import Cliente
    from models.credito import Credito
    from models.detalleventa import DetalleVenta
    from models.direccion import Direccion
    from models.pago import Pago


class EstadoVenta(enum.Enum):
    pendiente = "pendiente"
    pagada = "pagada"
    a_credito = "a_credito"
    cancelada = "cancelada"


class Venta(Base):
    __tablename__ = "venta"
    __table_args__ = (
        CheckConstraint(
            "(canal_venta = 'pagina' AND id_cliente IS NOT NULL AND id_administrador IS NULL) "
            "OR (canal_venta = 'tienda' AND id_administrador IS NOT NULL)",
            name="ck_venta_canal",
        ),
        CheckConstraint("descuento >= 0 AND descuento <= subtotal", name="ck_venta_descuento"),
        CheckConstraint("total = subtotal - descuento", name="ck_venta_total"),
    )

    id_venta: Mapped[int] = mapped_column(primary_key=True)
    id_cliente: Mapped[Optional[int]] = mapped_column(ForeignKey("cliente.id_usuario"))
    id_administrador: Mapped[Optional[int]] = mapped_column(ForeignKey("administrador.id_usuario"))
    id_direccion_envio: Mapped[Optional[int]] = mapped_column(ForeignKey("direccion.id_direccion"))
    fecha_venta: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    descuento: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0"))
    total: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    canal_venta: Mapped[Canal] = mapped_column(Enum(Canal))
    estado_venta: Mapped[EstadoVenta] = mapped_column(Enum(EstadoVenta), default=EstadoVenta.pendiente)

    cliente: Mapped[Optional["Cliente"]] = relationship(back_populates="ventas")
    administrador: Mapped[Optional["Administrador"]] = relationship(back_populates="ventas")
    direccion_envio: Mapped[Optional["Direccion"]] = relationship(back_populates="ventas")
    detalles: Mapped[list["DetalleVenta"]] = relationship(back_populates="venta")
    credito: Mapped[Optional["Credito"]] = relationship(back_populates="venta")
    pagos: Mapped[list["Pago"]] = relationship(back_populates="venta")
