"""Pruebas con AppTest de las aplicaciones del módulo 2.

Las ejecuta la CI con `uv run pytest`. La prueba de la base de datos crea
primero `brujula.duckdb` con el script de la propia lección.
"""

import subprocess
import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
CARPETA_CACHE = RAIZ / "02-datos-estado" / "01-ejecucion-cache"
CARPETA_SESION = RAIZ / "02-datos-estado" / "02-estado-sesion"
CARPETA_FORM = RAIZ / "02-datos-estado" / "03-formularios-seleccion"
CARPETA_BASE = RAIZ / "02-datos-estado" / "04-base-datos"


def test_ejecucion_cache_cuenta_las_lineas():
    at = AppTest.from_file(str(CARPETA_CACHE / "app.py")).run(timeout=30)
    assert not at.exception
    assert at.metric[0].label == "Líneas de venta"
    assert str(at.metric[0].value) == "5735"  # las filas de 2024
    assert "Datos leídos a las" in at.caption[0].value

    at.selectbox[0].set_value(2025).run(timeout=30)
    assert str(at.metric[0].value) == "6903"  # las filas de 2025


def test_estado_sesion_conserva_la_lista():
    at = AppTest.from_file(str(CARPETA_SESION / "app.py")).run(timeout=30)
    assert not at.exception
    producto = at.selectbox[1].value
    at.button[0].click().run(timeout=30)
    assert at.session_state["marcados"] == [producto]

    # La lista sobrevive al cambio de ciudad, porque vive en la sesión.
    at.selectbox[0].set_value("Valencia").run(timeout=30)
    assert at.session_state["marcados"] == [producto]


def test_sin_estado_la_lista_se_pierde():
    at = AppTest.from_file(str(CARPETA_SESION / "sin_estado.py")).run(timeout=30)
    assert not at.exception
    producto = at.selectbox[1].value
    at.button[0].click().run(timeout=30)
    assert any(producto in j.value for j in at.json)

    # Al cambiar de ciudad el fichero se ejecuta entero y la lista nace vacía.
    at.selectbox[0].set_value("Valencia").run(timeout=30)
    assert any("[]" in j.value for j in at.json)


def test_formulario_espera_al_envio():
    at = AppTest.from_file(str(CARPETA_FORM / "formulario.py")).run(timeout=30)
    assert not at.exception
    # El canal por defecto es el primero en orden alfabético: App.
    assert at.metric[0].label == "Líneas de venta en App"


def test_grafico_sin_seleccion_avesa():
    at = AppTest.from_file(str(CARPETA_FORM / "grafico.py")).run(timeout=30)
    assert not at.exception
    assert at.info[0].value == "Pulsa una barra para ver sus ventas"
    assert len(at.metric) == 0


@pytest.fixture(scope="module")
def base_duckdb():
    subprocess.run([sys.executable, str(CARPETA_BASE / "crear_base.py")], check=True)
    yield


def test_buscar_con_parametros(base_duckdb):
    at = AppTest.from_file(str(CARPETA_BASE / "buscar.py")).run(timeout=30)
    assert not at.exception
    assert str(at.metric[0].value) == "1"  # Hornillo Goriz

    # Un apóstrofo es solo texto: no rompe la consulta.
    at.text_input[0].set_value("Hornillo'").run(timeout=30)
    assert str(at.metric[0].value) == "0"


def test_buscar_mal_se_rompe_con_apostrofo(base_duckdb):
    at = AppTest.from_file(str(CARPETA_BASE / "buscar_mal.py")).run(timeout=30)
    assert not at.exception
    assert str(at.metric[0].value) == "1"

    at.text_input[0].set_value("Hornillo'").run(timeout=30)
    assert at.exception, "La consulta pegada debe fallar con un apóstrofo"