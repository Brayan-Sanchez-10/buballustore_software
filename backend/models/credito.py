from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Numeric, DateTime

class Credito(Base):
    __tablename__ = "Credito"


    id_venta
    total_credito
    saldo_pendiente
    fecha_inicio
    estado_credito