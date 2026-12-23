"""Una llamada con reintentos y registro, sin Streamlit dentro.

Copia este módulo a tu proyecto y envuélvele lo que se conecta a fuera:

    from cliente import con_reintentos

    datos = con_reintentos(lambda: bajar_informe(), intentos=3, espera=0.5)

La operación se pasa como función, así que las pruebas sustituyen la red por un
caso hecho a mano.
"""

from __future__ import annotations

import logging
import time
from collections.abc import Callable
from typing import Any

REGISTRO = logging.getLogger("cliente")


def con_reintentos(
    operacion: Callable[[], Any],
    intentos: int = 3,
    espera: float = 0.0,
    registro: logging.Logger | None = None,
) -> Any:
    """Ejecuta `operacion` hasta que no falle; si falla siempre, relanza."""
    registro = registro or REGISTRO
    ultimo: Exception | None = None

    for numero in range(1, intentos + 1):
        try:
            return operacion()
        except Exception as error:
            ultimo = error
            registro.warning("Intento %d de %d fallido: %s", numero, intentos, error)
            if numero < intentos and espera:
                time.sleep(espera)

    assert ultimo is not None
    raise ultimo


def pedir_datos(
    operacion: Callable[[], Any],
    aviso: str = "No se han podido leer los datos.",
    **opciones: Any,
) -> tuple[Any, str | None]:
    """Igual que con_reintentos, pero devuelve el error en vez de relanzarlo."""
    try:
        return operacion(), None
    except Exception as error:
        return None, f"{aviso} Detalle: {error}"
