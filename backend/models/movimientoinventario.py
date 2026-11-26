import enum
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.variante import Variante


class TipoMovimiento(enum.Enum):
    entrada = "entrada"
    salida = "salida"
    devolucion = "devolucion"
    ajuste = "ajuste"


class MovimientoInventario(Base):
    __tablename__ = "movimientoinventario"

    id_movimiento: Mapped[int] = mapped_column(primary_key=True)
    id_variante: Mapped[int] = mapped_column(ForeignKey("variante.id_variante"))
    tipo: Mapped[TipoMovimiento] = mapped_column(Enum(TipoMovimiento))
    cantidad: Mapped[int]
    motivo: Mapped[str] = mapped_column(String(100))
    fecha: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    variante: Mapped["Variante"] = relationship(back_populates="movimientos")




