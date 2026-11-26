import enum
from datetime import datetime, timezone
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.cuota import Cuota
    from models.venta import Venta


class EstadoCredito(enum.Enum):
    activo = "activo"
    en_mora = "en_mora"
    pagado = "pagado"
    cancelado = "cancelado"


class Credito(Base):
    __tablename__ = "credito"

    id_venta: Mapped[int] = mapped_column(ForeignKey("venta.id_venta"), primary_key=True)
    total_credito: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    cuota_inicial: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0"))
    numero_cuotas: Mapped[int]
    tasa_interes: Mapped[Decimal] = mapped_column(Numeric(5, 2))
    saldo_pendiente: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    fecha_inicio: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
    estado_credito: Mapped[EstadoCredito] = mapped_column(Enum(EstadoCredito), default=EstadoCredito.activo)

    venta: Mapped["Venta"] = relationship(back_populates="credito")
    cuotas: Mapped[list["Cuota"]] = relationship(back_populates="credito")
