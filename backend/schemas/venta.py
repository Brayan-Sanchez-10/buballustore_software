from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from models.venta import CanalVenta, EstadoVenta
from schemas.detalleventa import DetalleVentaCreate, DetalleVentaResponse


class VentaCreate(BaseModel):
    """Compra en la web: el cliente sale del usuario autenticado."""
    id_direccion_envio: Optional[int] = None
    detalles: list[DetalleVentaCreate] = Field(min_length=1)


class VentaMostradorCreate(VentaCreate):
    """Venta en el punto físico: solo la app de escritorio, con un administrador."""
    id_cliente: Optional[int] = None
    descuento: Decimal = Field(default=Decimal("0"), ge=0)


class VentaCancelar(BaseModel):
    motivo: str = Field(min_length=1, max_length=100)


class VentaResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id_venta: int
    id_cliente: Optional[int]
    id_administrador: Optional[int]
    id_direccion_envio: Optional[int]
    fecha_venta: datetime
    subtotal: Decimal
    descuento: Decimal
    total: Decimal
    canal_venta: CanalVenta
    estado_venta: EstadoVenta
    detalles: list[DetalleVentaResponse]