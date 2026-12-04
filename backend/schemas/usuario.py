from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from models.usuario import Rol


class UsuarioCreate(BaseModel):
    nombre: str = Field(max_length=30)
    email: EmailStr
    telefono: str = Field(max_length=30)
    documento: str = Field(max_length=20)
    contrasena: str = Field(min_length=8, max_length=72)


class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = Field(default=None, max_length=30)
    email: Optional[EmailStr] = None
    telefono: Optional[str] = Field(default=None, max_length=30)
    documento: Optional[str] = Field(default=None, max_length=20)


class UsuarioUpdateContrasena(BaseModel):
    codigo: str
    contrasena_nueva: str = Field(min_length=8, max_length=72)


class UsuarioResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_usuario: int
    nombre: str
    email: str
    telefono: str
    documento: str
    rol: Rol
    activo: bool
    fecha_creacion: datetime