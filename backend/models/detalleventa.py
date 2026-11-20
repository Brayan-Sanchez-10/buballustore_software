from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Integer, Numeric, DateTime, Column, ForeignKey

class DetalleVenta(Base):
    __tablename__ = "DetalleVenta"


    id_detalle_venta = Column(Integer, primary_key=True, autoincrement=True)
    id_venta = Column(Integer, ForeignKey("Venta.id_venta"), Ondelate = "CASCADE")
    id_articulo = Column(Integer, ForeignKey("Articulo.id_articulo"), Ondelate = True)
    cantidad = Column(Integer, nullable= False)
    precio_unitario = Column(Numeric(10,2), nullable= False)
    subtotal = Column(Numeric(10,2), nullable= False)

