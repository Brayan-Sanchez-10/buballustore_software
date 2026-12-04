from pydantic import BaseModel, ConfigDict

from schemas.usuario import UsuarioResponse


class ClienteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_usuario : int
    usuario : UsuarioResponse

