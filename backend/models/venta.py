import enum
from datetime import datetime, timezone
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.cliente import Cliente
    from models.credito import Credito
    from models.detalleventa import DetalleVenta
    from models.direccion import Direccion
    from models.pago import Pago


class CanalVenta(enum.Enum):
    pagina = "pagina web"
    tienda = "tienda fisica"


class EstadoVenta(enum.Enum):
    pendiente = "pendiente"
    pagada = "pagada"
    a_credito = "a_credito"
    cancelada = "cancelada"


class Venta(Base):
    __tablename__ = "venta"

    id_venta: Mapped[int] = mapped_column(primary_key=True)
    id_cliente: Mapped[Optional[int]] = mapped_column(ForeignKey("cliente.id_usuario"))
    id_administrador: Mapped[Optional[int]] = mapped_column(ForeignKey("administrador.id_usuario"))
    id_direccion_envio: Mapped[Optional[int]] = mapped_column(ForeignKey("direccion.id_direccion"))
    fecha_venta: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    descuento: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0"))
    total: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    canal_venta: Mapped[CanalVenta] = mapped_column(Enum(CanalVenta))
    estado_venta: Mapped[EstadoVenta] = mapped_column(Enum(EstadoVenta), default=EstadoVenta.pendiente)

    cliente: Mapped[Optional["Cliente"]] = relationship(back_populates="ventas")
    administrador: Mapped[Optional["Administrador"]] = relationship(back_populates="ventas")
    direccion_envio: Mapped[Optional["Direccion"]] = relationship(back_populates="ventas")
    detalles: Mapped[list["DetalleVenta"]] = relationship(back_populates="venta")
    credito: Mapped[Optional["Credito"]] = relationship(back_populates="venta")
    pagos: Mapped[list["Pago"]] = relationship(back_populates="venta")