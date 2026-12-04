from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class DireccionCreate(BaseModel):
    ciudad: str = Field(min_length=1, max_length=50)
    barrio: str = Field(min_length=1, max_length=50)
    direccion_datos: str = Field(min_length=1, max_length=100)
    es_principal: bool = False


class DireccionUpdate(BaseModel):
    ciudad: Optional[str] = Field(default=None, min_length=1, max_length=50)
    barrio: Optional[str] = Field(default=None, min_length=1, max_length=50)
    direccion_datos: Optional[str] = Field(default=None, min_length=1, max_length=100)
    es_principal: Optional[bool] = None


class DireccionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_direccion: int
    id_cliente: int
    ciudad: str
    barrio: str
    direccion_datos: str
    es_principal: bool