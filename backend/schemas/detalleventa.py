from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class DetalleVentaCreate(BaseModel):
    id_variante: int
    cantidad: int = Field(gt=0)


class DetalleVentaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_detalle: int
    id_variante: int
    cantidad: int
    precio_unitario: Decimal
    subtotal: Decimal