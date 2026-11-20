from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Numeric, DateTime, Column, Integer, ForeignKey

class Articulo(Base):
    __tablename__ = "Articulo"


    id_articulo = Column(Integer, primary_key=True, autoincrement= True)
    id_categoria = Column(Integer, ForeignKey("Categoria.id_categoria"), ondelate = "CASCADE")
    nombre_articulo = Column(String(30), nullable=False)
    stock_articulo = Column(Integer, nullable= False)
    precio_articulo = Column(Numeric(10,2), nullable= False)
    estado_articulo = Column(Enum("Disponible", "Agotado"), nullable= False)

    