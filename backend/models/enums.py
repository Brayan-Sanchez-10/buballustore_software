"""Enums compartidos entre varios modelos (evita imports circulares en runtime)."""
import enum


class Canal(enum.Enum):
    """Se usa en Venta.canal_venta y en Usuario.canal_registro."""
    pagina = "pagina"
    tienda = "tienda"


class MetodoPago(enum.Enum):
    """Se usa en Pago, Gasto y Compra."""
    efectivo = "efectivo"
    tarjeta = "tarjeta"
    transferencia = "transferencia"
    otro = "otro"


class TipoPago(enum.Enum):
    contado = "contado"
    cuota_inicial = "cuota_inicial"
    cuota = "cuota"
