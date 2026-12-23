"""Pruebas con AppTest de las aplicaciones del módulo 5.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección,
cambia un control y comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "05-layout"


def test_columnas_con_filtros():
    at = AppTest.from_file(str(MODULO / "01-columnas" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.selectbox[0].value == "Los dos años"
    assert at.segmented_control[0].value == ["Web"]
    assert at.metric[0].value == "489.198 €"
    assert at.metric[1].value == "3.380"


def test_columnas_cambia_el_anio():
    at = AppTest.from_file(str(MODULO / "01-columnas" / "app.py")).run(timeout=90)
    at.selectbox[0].set_value("2025").run(timeout=90)
    assert at.metric[0].value == "267.492 €"
    assert at.metric[1].value == "1.824"


def test_rejilla():
    at = AppTest.from_file(str(MODULO / "01-columnas" / "rejilla.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].label == "Ropa"
    assert at.metric[0].value == "241.197 €"


def test_pestanas_y_expanders():
    at = AppTest.from_file(
        str(MODULO / "02-pestanas-y-expanders" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert len(at.get("tabs")) == 3
    assert len(at.expander) == 1
    assert len(at.dataframe[0].value) == 200


def test_contexto_con_popovers():
    at = AppTest.from_file(
        str(MODULO / "02-pestanas-y-expanders" / "contexto.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "866.688 €"
    assert len(at.get("popover")) == 2


def test_barra_lateral():
    at = AppTest.from_file(str(MODULO / "03-barra-lateral" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "197.410 €"
    assert at.metric[1].value == "2.843"


def test_barra_lateral_sin_ciudad():
    at = AppTest.from_file(str(MODULO / "03-barra-lateral" / "app.py")).run(timeout=90)
    at.multiselect[0].set_value([]).run(timeout=90)
    assert len(at.metric) == 0
    assert "Elige al menos una ciudad" in at.info[0].value


def test_barra_lateral_por_secciones():
    at = AppTest.from_file(
        str(MODULO / "03-barra-lateral" / "secciones.py")
    ).run(timeout=90)
    assert not at.exception
    assert len(at.dataframe[0].value) == 10


def test_contenedores():
    at = AppTest.from_file(
        str(MODULO / "04-contenedores-y-dialogos" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "8.717 €"
    assert at.success[0].value.startswith("Listo")


def test_dialogo():
    at = AppTest.from_file(
        str(MODULO / "04-contenedores-y-dialogos" / "dialogo.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "39"

    at.button[0].click().run(timeout=90)
    assert len(at.get("dialog")) == 1
