"""Pruebas con AppTest de la aplicación de varias páginas del módulo 3.

Las ejecuta la CI con `uv run pytest`. Las pruebas de la lección de pruebas
están dentro de su propia carpeta, `03-entregar-aplicacion/02-probar-app/`.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP_VARIAS = (
    Path(__file__).resolve().parents[1]
    / "03-entregar-aplicacion"
    / "01-varias-paginas"
    / "app.py"
)


def test_ventas_con_los_tres_canales():
    at = AppTest.from_file(str(APP_VARIAS)).run(timeout=30)
    assert not at.exception
    assert at.metric[0].label == "Ventas"
    assert at.metric[0].value == "866.688 €"
    assert at.metric[1].value == "6.043"


def test_ventas_solo_la_web():
    at = AppTest.from_file(str(APP_VARIAS)).run(timeout=30)
    at.segmented_control(key="canal").set_value(["Web"]).run(timeout=30)
    assert at.metric[0].value == "489.198 €"
    assert at.metric[1].value == "3.380"


def test_sin_canal_no_hay_indicadores():
    at = AppTest.from_file(str(APP_VARIAS)).run(timeout=30)
    at.segmented_control(key="canal").set_value([]).run(timeout=30)
    assert len(at.metric) == 0
    assert "Elige al menos un canal" in at.info[0].value