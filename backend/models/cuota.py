from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Numeric, DateTime, Column

class Cuota(Base):
    __tablename__ = "Cuota"

    id_cuota = Column
    id_credito
    numero_cuota
    valor_cuota
    fecha_vencimiento
    fecha_pago
    estado_cuota