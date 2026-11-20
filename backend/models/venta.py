from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Integer, DateTime, Column, ForeignKey, Numeric
from datetime import datetime
class Venta(Base):
    __tablename__ = "Venta"


    id_venta = Column(Integer, primary_key=True, autoincrement= True )
    id_cliente = Column(String(30), ForeignKey("Cliente.id_cliente"), Ondelate = "CASCADE")
    id_administrador = Column(String(30), ForeignKey("Administrador.id_administrador"), Ondelate = "CASCADE", nullable= True)
    fecha_venta = Column(DateTime, default= datetime.now, nullable=False)
    total_venta = Column(Numeric(10,2), nullable=False)
    forma_pago = Column(Enum("efectivo", "transferencia", "credito"), nullable= False)
    canal_venta = Column(Enum("tienda", "web"), nullable=False)
    estado_venta = Column(Enum("completada"))
