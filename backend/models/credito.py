import enum
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from models.utils import utcnow

if TYPE_CHECKING:
    from models.cuota import Cuota
    from models.venta import Venta


class EstadoCredito(enum.Enum):
    activo = "activo"
    pagado = "pagado"
    cancelado = "cancelado"


class Credito(Base):
    __tablename__ = "credito"
    __table_args__ = (
        CheckConstraint("monto_financiado > 0", name="ck_credito_monto"),
        CheckConstraint("cuota_inicial >= 0", name="ck_credito_inicial"),
        CheckConstraint("numero_cuotas > 0", name="ck_credito_cuotas"),
        CheckConstraint("tasa_interes >= 0", name="ck_credito_tasa"),
    )

    id_venta: Mapped[int] = mapped_column(ForeignKey("venta.id_venta"), primary_key=True)
    monto_financiado: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    cuota_inicial: Mapped[Decimal] = mapped_column(Numeric(12, 2), default=Decimal("0"))
    numero_cuotas: Mapped[int]
    tasa_interes: Mapped[Decimal] = mapped_column(Numeric(6, 4))
    fecha_inicio: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    estado_credito: Mapped[EstadoCredito] = mapped_column(Enum(EstadoCredito), default=EstadoCredito.activo)

    venta: Mapped["Venta"] = relationship(back_populates="credito")
    cuotas: Mapped[list["Cuota"]] = relationship(back_populates="credito")
