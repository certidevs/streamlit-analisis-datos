"""Pruebas con AppTest de las aplicaciones del módulo 1.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección,
cambia un control y comprueba lo que se ve en la página, sin abrir el
navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
APP_PRIMERA = RAIZ / "01-primera-aplicacion" / "01-primera-app" / "app.py"
APP_INDICADORES = RAIZ / "01-primera-aplicacion" / "02-indicadores-tablas" / "app.py"
APP_FILTROS = RAIZ / "01-primera-aplicacion" / "03-filtros" / "app.py"
APP_PANTALLA = RAIZ / "01-primera-aplicacion" / "04-ordenar-pantalla" / "app.py"


def test_primera_app_madrid_por_defecto():
    at = AppTest.from_file(str(APP_PRIMERA)).run(timeout=30)
    assert not at.exception
    assert at.selectbox[0].value == "Madrid"
    assert at.metric[0].label == "Ventas de la ciudad"
    assert at.metric[0].value == "2449 €"


def test_primera_app_valencia():
    at = AppTest.from_file(str(APP_PRIMERA)).run(timeout=30)
    at.selectbox[0].set_value("Valencia").run(timeout=30)
    assert at.metric[0].value == "1268 €"


def test_indicadores_de_2025():
    at = AppTest.from_file(str(APP_INDICADORES)).run(timeout=30)
    assert not at.exception
    assert at.metric[0].label == "Ventas"
    assert at.metric[0].value == "468.401 €"
    assert at.metric[1].value == "3.288"
    assert at.metric[2].value == "142 €"
    assert str(at.metric[3].value) == "151"
    assert len(at.dataframe) == 1


def test_filtros_con_todo_marcado():
    at = AppTest.from_file(str(APP_FILTROS)).run(timeout=30)
    assert not at.exception
    assert at.metric[0].value == "468.401 €"
    assert at.metric[1].value == "3.288"


def test_filtros_solo_la_web():
    at = AppTest.from_file(str(APP_FILTROS)).run(timeout=30)
    at.segmented_control[0].set_value(["Web"]).run(timeout=30)
    assert at.metric[0].value == "267.492 €"
    assert at.metric[1].value == "1.824"


def test_filtros_sin_canal_avisan():
    at = AppTest.from_file(str(APP_FILTROS)).run(timeout=30)
    at.segmented_control[0].set_value([]).run(timeout=30)
    assert len(at.metric) == 0
    assert "Elige al menos un canal" in at.info[0].value


def test_ordenar_pantalla():
    at = AppTest.from_file(str(APP_PANTALLA)).run(timeout=30)
    assert not at.exception
    assert at.metric[0].value == "468.401 €"
    assert at.metric[1].value == "3.288"
    assert at.metric[2].value == "142 €"