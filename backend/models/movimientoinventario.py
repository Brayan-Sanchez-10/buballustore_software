import enum
from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CheckConstraint, DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base
from models.utils import utcnow

if TYPE_CHECKING:
    from models.variante import Variante


class TipoMovimiento(enum.Enum):
    entrada = "entrada"
    salida = "salida"
    devolucion = "devolucion"
    ajuste = "ajuste"


class MovimientoInventario(Base):
    __tablename__ = "movimientoinventario"
    __table_args__ = (
        CheckConstraint("cantidad <> 0", name="ck_movimiento_cantidad"),

        CheckConstraint(
            "id_detalle_venta IS NULL OR id_detalle_compra IS NULL",
            name="ck_movimiento_origen",
        ),
    )

    id_movimiento: Mapped[int] = mapped_column(primary_key=True)
    id_variante: Mapped[int] = mapped_column(ForeignKey("variante.id_variante"))
    id_administrador: Mapped[Optional[int]] = mapped_column(ForeignKey("administrador.id_usuario"))
    id_detalle_venta: Mapped[Optional[int]] = mapped_column(ForeignKey("detalleventa.id_detalle"))
    id_detalle_compra: Mapped[Optional[int]] = mapped_column(ForeignKey("detallecompra.id_detalle_compra"))
    tipo: Mapped[TipoMovimiento] = mapped_column(Enum(TipoMovimiento))
    cantidad: Mapped[int]
    motivo: Mapped[str] = mapped_column(String(100))
    fecha: Mapped[datetime] = mapped_column(DateTime, default=utcnow)

    variante: Mapped["Variante"] = relationship(back_populates="movimientos")
