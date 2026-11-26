import enum
from datetime import datetime, timezone
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.cuota import Cuota
    from models.venta import Venta


class MetodoPago(enum.Enum):
    efectivo = "efectivo"
    tarjeta = "tarjeta"
    transferencia = "transferencia"
    otro = "otro"


class Pago(Base):
    __tablename__ = "pago"

    id_pago: Mapped[int] = mapped_column(primary_key=True)
    id_venta: Mapped[int] = mapped_column(ForeignKey("venta.id_venta"))
    id_cuota: Mapped[Optional[int]] = mapped_column(ForeignKey("cuota.id_cuota"))
    id_administrador: Mapped[Optional[int]] = mapped_column(
        ForeignKey("administrador.id_usuario")
    )
    monto: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    fecha_pago: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )
    metodo_pago: Mapped[MetodoPago] = mapped_column(Enum(MetodoPago))

    venta: Mapped["Venta"] = relationship(back_populates="pagos")
    cuota: Mapped[Optional["Cuota"]] = relationship(back_populates="pagos")
    administrador: Mapped[Optional["Administrador"]] = relationship(back_populates="pagos")