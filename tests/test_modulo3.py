"""Pruebas con AppTest de las aplicaciones del módulo 3.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección,
cambia un control y comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "03-widgets-entrada"


def test_botones_sin_datos():
    at = AppTest.from_file(str(MODULO / "01-botones" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.button[1].disabled
    assert "informe" in at.info[0].value.lower()


def test_botones_con_datos():
    at = AppTest.from_file(str(MODULO / "01-botones" / "app.py")).run(timeout=60)
    at.button[0].click().run(timeout=60)
    at.button[1].click().run(timeout=60)
    assert at.success[0].value.startswith("Informe generado con 141")


def test_descargas():
    at = AppTest.from_file(str(MODULO / "01-botones" / "descargas.py")).run(timeout=60)
    assert not at.exception
    assert len(at.download_button) == 3


def test_entradas_de_texto_y_numero():
    at = AppTest.from_file(
        str(MODULO / "02-entradas-de-texto-y-numero" / "app.py")
    ).run(timeout=60)
    assert not at.exception
    assert "líneas" in at.markdown[0].value


def test_entradas_sin_resultados():
    at = AppTest.from_file(
        str(MODULO / "02-entradas-de-texto-y-numero" / "app.py")
    ).run(timeout=60)
    at.number_input[0].set_value(500.0).run(timeout=60)
    assert "Ninguna línea" in at.warning[0].value


def test_selectores():
    at = AppTest.from_file(str(MODULO / "03-selectores" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.selectbox[0].value == "Mochilas"
    assert at.multiselect[0].value == ["Web", "Tienda"]


def test_selectores_sin_canal():
    at = AppTest.from_file(str(MODULO / "03-selectores" / "app.py")).run(timeout=60)
    at.multiselect[0].set_value([]).run(timeout=60)
    assert "al menos un canal" in at.warning[0].value


def test_filtros_todo_marcado():
    at = AppTest.from_file(str(MODULO / "03-selectores" / "filtros.py")).run(timeout=60)
    assert not at.exception
    assert at.metric[0].value == "866.688 €"
    assert at.metric[1].value == "6.043"


def test_filtros_sin_canal_avisam():
    at = AppTest.from_file(str(MODULO / "03-selectores" / "filtros.py")).run(timeout=60)
    at.segmented_control[0].set_value([]).run(timeout=60)
    assert len(at.metric) == 0
    assert "Elige al menos un canal" in at.info[0].value


def test_sliders_y_conmutadores():
    at = AppTest.from_file(
        str(MODULO / "04-sliders-y-conmutadores" / "app.py")
    ).run(timeout=60)
    assert not at.exception
    assert at.slider[0].value == 100
    assert len(at.dataframe) == 0


def test_sliders_con_tabla():
    at = AppTest.from_file(
        str(MODULO / "04-sliders-y-conmutadores" / "app.py")
    ).run(timeout=60)
    at.checkbox[0].check().run(timeout=60)
    assert len(at.dataframe) == 1


def test_grafico_color():
    at = AppTest.from_file(
        str(MODULO / "04-sliders-y-conmutadores" / "grafico_color.py")
    ).run(timeout=60)
    assert not at.exception
    assert at.color_picker[0].value == "#FF4B4B"


def test_carga_de_archivos():
    at = AppTest.from_file(
        str(MODULO / "05-carga-de-archivos" / "app.py")
    ).run(timeout=60)
    assert not at.exception
    assert "Sin ficheros" in at.caption[0].value


def test_valoraciones():
    at = AppTest.from_file(
        str(MODULO / "05-carga-de-archivos" / "valoraciones.py")
    ).run(timeout=60)
    assert not at.exception
    assert "0" in at.caption[0].value
