from database.db import Base
from sqlalchemy.orm import relationship
from sqlalchemy import String, Enum, Numeric, DateTime

class Categoria(Base):
    __tablename__ = "Categoria"


    id_categoria
    nombre_categoria