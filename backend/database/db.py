from sqlalchemy import create_engine #permite crear una conexion entre python y la base de datos
from sqlalchemy.orm import sessionmaker, DeclarativeBase #sessionmaker sirve para crear sesion de base de datos
#lo que permite hacer un crud en una base de datos
# declarative_base sirve para crear una clase base donde heredan todos los modelos

from dotenv import load_dotenv #importa la funcion que nos permite leer variables de entorno
import os #modulo de python para trabajr con el sistema operativo

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')
if not DATABASE_URL:
    raise RuntimeError("Falta DATABASE_URL en el archivo .env")

engine  = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autoflush=False, bind=engine) #Declaramos la forma general de crear sesiones. bind=engine: todas las sesiones usaran este engine, autocommit=false los cambios No se guardan automaticamente; autoflush=false evitar que SQLAlchemy envie cambios automaticamente a la db

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    print("Sesion creada")
    try:
        yield db
    finally:
        print("Sesion finalizada")
        db.close()