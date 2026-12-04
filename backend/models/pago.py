from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from models.enums import MetodoPago, TipoPago
from models.utils import utcnow

if TYPE_CHECKING:
    from models.administrador import Administrador
    from models.cuota import Cuota
    from models.venta import Venta


class Pago(Base):
    __tablename__ = "pago"
    __table_args__ = (
        CheckConstraint("monto > 0", name="ck_pago_monto"),
        CheckConstraint(
            "(tipo_pago = 'cuota' AND id_cuota IS NOT NULL) "
            "OR (tipo_pago <> 'cuota' AND id_cuota IS NULL)",
            name="ck_pago_tipo_cuota",
        ),
    )

    id_pago: Mapped[int] = mapped_column(primary_key=True)
    id_venta: Mapped[int] = mapped_column(ForeignKey("venta.id_venta"))
    id_cuota: Mapped[Optional[int]] = mapped_column(ForeignKey("cuota.id_cuota"))
    id_administrador: Mapped[Optional[int]] = mapped_column(ForeignKey("administrador.id_usuario"))
    monto: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    fecha_pago: Mapped[datetime] = mapped_column(DateTime, default=utcnow)
    metodo_pago: Mapped[MetodoPago] = mapped_column(Enum(MetodoPago))
    tipo_pago: Mapped[TipoPago] = mapped_column(Enum(TipoPago))

    venta: Mapped["Venta"] = relationship(back_populates="pagos")
    cuota: Mapped[Optional["Cuota"]] = relationship(back_populates="pagos")
    administrador: Mapped[Optional["Administrador"]] = relationship(back_populates="pagos")
