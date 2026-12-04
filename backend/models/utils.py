from datetime import datetime, timezone


def utcnow() -> datetime:
    """Ahora en UTC, sin zona horaria (naive), para guardar en MariaDB.

    Todas las fechas con hora se guardan así; la conversión a hora de
    Colombia se hace solo al mostrarlas (API, web, app de escritorio).
    """
    return datetime.now(timezone.utc).replace(tzinfo=None)
