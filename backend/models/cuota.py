import enum
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

from sqlalchemy import Date, Enum, ForeignKey, Numeric, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.credito import Credito
    from models.pago import Pago


class EstadoCuota(enum.Enum):
    pendiente = "pendiente"
    parcial = "parcial"
    pagada = "pagada"
    vencida = "vencida"


class Cuota(Base):
    __tablename__ = "cuota"
    __table_args__ = (UniqueConstraint("id_credito", "numero_cuota"),)

    id_cuota: Mapped[int] = mapped_column(primary_key=True)
    id_credito: Mapped[int] = mapped_column(ForeignKey("credito.id_venta"))
    numero_cuota: Mapped[int]
    valor_cuota: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    fecha_vencimiento: Mapped[date] = mapped_column(Date)
    estado_cuota: Mapped[EstadoCuota] = mapped_column(Enum(EstadoCuota), default=EstadoCuota.pendiente)

    credito: Mapped["Credito"] = relationship(back_populates="cuotas")
    pagos: Mapped[list["Pago"]] = relationship(back_populates="cuota")