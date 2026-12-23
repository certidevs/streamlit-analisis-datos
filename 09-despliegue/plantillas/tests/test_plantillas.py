"""Pruebas de las piezas listas para llevar.

Se ejecutan con `uv run pytest 09-despliegue/plantillas/tests -q`. No tocan la
red ni los datos del repositorio: cada prueba lleva su caso hecho a mano.
"""

import logging
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from cliente import con_reintentos, pedir_datos  # noqa: E402
from informe import euros, informe_texto, resumen  # noqa: E402

VENTAS = pd.DataFrame(
    {
        "canal": ["Web", "Web", "App"],
        "pedido_id": [1, 2, 3],
        "importe": [120.0, 30.0, 30.0],
    }
)


def test_euros_pone_el_separador_espanol():
    assert euros(1234.6) == "1.235 €"
    assert euros(0) == "0 €"


def test_resumen_agrupa_y_ordena():
    tabla = resumen(VENTAS)
    assert tabla["canal"].tolist() == ["Web", "App"]
    assert tabla["importe"].tolist() == [150.0, 30.0]
    assert tabla["pedidos"].tolist() == [2, 1]
    assert tabla["ticket"].tolist() == [75.0, 30.0]


def test_resumen_de_un_fichero_vacio():
    tabla = resumen(VENTAS.head(0))
    assert tabla.empty
    assert list(tabla.columns) == ["canal", "importe", "pedidos", "ticket"]


def test_informe_texto_lleva_el_total():
    texto = informe_texto(VENTAS)
    assert "Total: 180 €" in texto
    assert texto.splitlines()[0] == "Resumen de ventas"


def test_con_reintentos_devuelve_el_resultado():
    assert con_reintentos(lambda: "ok") == "ok"


def test_con_reintentos_lo_intenta_varias_veces():
    intentos = {"numero": 0}

    def falla_dos_veces():
        intentos["numero"] += 1
        if intentos["numero"] < 3:
            raise ValueError("aún no")
        return "al fin"

    assert con_reintentos(falla_dos_veces, intentos=3) == "al fin"
    assert intentos["numero"] == 3


def test_con_reintentos_relanza_el_ultimo_error():
    def falla_siempre():
        raise ValueError("siempre falla")

    try:
        con_reintentos(falla_siempre, intentos=2)
    except ValueError as error:
        assert str(error) == "siempre falla"
    else:
        raise AssertionError("debía relanzar el error")


def test_con_reintentos_registra_cada_fallo(caplog):
    def falla():
        raise ValueError("roto")

    with caplog.at_level(logging.WARNING):
        try:
            con_reintentos(falla, intentos=2, registro=logging.getLogger("prueba"))
        except ValueError:
            pass

    assert caplog.records[0].message.startswith("Intento 1 de 2")


def test_pedir_datos_devuelve_el_aviso():
    resultado, aviso = pedir_datos(lambda: (_ for _ in ()).throw(ValueError("x")))
    assert resultado is None
    assert "No se han podido leer" in aviso
    assert "x" in aviso
