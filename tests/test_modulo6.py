"""Pruebas con AppTest de las aplicaciones del módulo 6.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección y
comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "06-datos"


def test_tabla_de_datos():
    at = AppTest.from_file(str(MODULO / "01-tabla-de-datos" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.multiselect[0].value) == 5
    assert len(at.dataframe[0].value) == 500


def test_formato_de_columnas():
    at = AppTest.from_file(
        str(MODULO / "01-tabla-de-datos" / "formato.py")
    ).run(timeout=90)
    assert not at.exception
    assert len(at.dataframe[0].value) == 36


def test_editor_sin_cambios():
    at = AppTest.from_file(str(MODULO / "02-editor-de-datos" / "app.py")).run(timeout=90)
    assert not at.exception
    assert "Sin cambios" in at.caption[0].value


def test_editor_con_filas():
    at = AppTest.from_file(str(MODULO / "02-editor-de-datos" / "filas.py")).run(timeout=90)
    assert not at.exception
    assert "10 filas" in at.caption[0].value

    at.button[0].click().run(timeout=90)
    assert at.success[0].value == "Guardado en la sesión."


def test_tablas_metricas_y_json():
    at = AppTest.from_file(
        str(MODULO / "03-tablas-metricas-y-json" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "468.401 €"
    assert at.metric[0].delta == "+17.6 %"
    assert at.metric[1].value == "3.288"


def test_panel_ejecutivo():
    at = AppTest.from_file(
        str(MODULO / "03-tablas-metricas-y-json" / "panel.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "468.401 €"
    assert at.metric[2].value == "142 €"
    assert at.metric[3].value == "6.903"


@pytest.mark.skipif(
    not (MODULO / "04-conexiones-datos" / "brujula.duckdb").exists(),
    reason="hace falta crear la base: uv run python 06-datos/04-conexiones-datos/crear_base.py",
)
def test_buscar_en_la_base():
    at = AppTest.from_file(str(MODULO / "04-conexiones-datos" / "buscar.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "1"
    assert at.text_input[0].value == "Hornillo"
