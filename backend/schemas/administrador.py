from pydantic import BaseModel, ConfigDict

from models.administrador import Cargo
from schemas.usuario import UsuarioCreate, UsuarioResponse 


class AdminCreate(UsuarioCreate):
    cargo: Cargo = Cargo.empleado


class AdminUpdateCargo(BaseModel):
    cargo: Cargo


class AdminResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_usuario: int
    cargo: Cargo
    usuario: UsuarioResponse
