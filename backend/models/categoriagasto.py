import enum
from typing import TYPE_CHECKING

from sqlalchemy import Enum, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.db import Base

if TYPE_CHECKING:
    from models.gasto import Gasto


class TipoGasto(enum.Enum):
    operativo = "operativo"
    inversion = "inversion"


class CategoriaGasto(Base):
    __tablename__ = "categoriagasto"

    id_categoria_gasto: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(50), unique=True)
    tipo: Mapped[TipoGasto] = mapped_column(
        Enum(TipoGasto), default=TipoGasto.operativo
    )

    gastos: Mapped[list["Gasto"]] = relationship(back_populates="categoria_gasto")