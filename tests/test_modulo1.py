"""Pruebas con AppTest de las aplicaciones del módulo 1.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección,
cambia un control y comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "01-introduccion-instalacion"


def test_que_es_streamlit():
    at = AppTest.from_file(str(MODULO / "01-que-es-streamlit" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.title[0].value == "Ventas de la semana"
    assert len(at.dataframe) == 1


def test_instalar_el_entorno():
    at = AppTest.from_file(str(MODULO / "02-instalar-el-entorno" / "app.py")).run(timeout=60)
    assert not at.exception
    assert len(at.metric) == 0
    assert at.markdown[0].value == "Hola, Streamlit."


def test_primera_aplicacion_madrid_por_defecto():
    at = AppTest.from_file(
        str(MODULO / "03-tu-primera-aplicacion" / "app.py")
    ).run(timeout=60)
    assert not at.exception
    assert at.selectbox[0].value == "Madrid"
    assert at.metric[0].label == "Ventas de la ciudad"
    assert at.metric[0].value == "2449 €"


def test_primera_aplicacion_valencia():
    at = AppTest.from_file(
        str(MODULO / "03-tu-primera-aplicacion" / "app.py")
    ).run(timeout=60)
    at.selectbox[0].set_value("Valencia").run(timeout=60)
    assert at.metric[0].value == "1268 €"


def test_ejecucion_y_configuracion_sin_secretos():
    at = AppTest.from_file(str(MODULO / "04-ejecucion-y-configuracion" / "app.py")).run(
        timeout=60
    )
    assert not at.exception
    assert "secrets.toml" in at.info[0].value


def test_modelo_de_ejecucion():
    at = AppTest.from_file(
        str(MODULO / "01-que-es-streamlit" / "modelo_ejecucion.py")
    ).run(timeout=60)
    assert not at.exception
    assert at.slider[0].value == 1000
    assert len(at.markdown) >= 1
