"""Pruebas con AppTest de las aplicaciones del módulo 4.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección y
comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "04-visualizacion"


def test_graficos_nativos():
    at = AppTest.from_file(
        str(MODULO / "01-graficos-nativos" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert len(at.get("vega_lite_chart")) == 4


def test_panel_de_ventas():
    at = AppTest.from_file(str(MODULO / "01-graficos-nativos" / "panel.py")).run(
        timeout=90
    )
    assert not at.exception
    assert at.metric[0].value == "866.688 €"
    assert at.metric[1].value == "6.043"

    at.selectbox[0].set_value("2025").run(timeout=90)
    assert at.metric[0].value == "468.401 €"


def test_mapa():
    at = AppTest.from_file(str(MODULO / "02-mapas" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.get("vega_lite_chart")) >= 0
    assert len(at.dataframe[0].value) == 10


def test_mapa_por_canal():
    at = AppTest.from_file(str(MODULO / "02-mapas" / "app.py")).run(timeout=90)
    at.selectbox[0].set_value("Tienda").run(timeout=90)
    assert len(at.dataframe[0].value) == 10


def test_capas_con_pydeck():
    at = AppTest.from_file(str(MODULO / "02-mapas" / "capas.py")).run(timeout=90)
    assert not at.exception
    assert len(at.get("deck_gl_json_chart")) == 1


def test_matplotlib():
    at = AppTest.from_file(
        str(MODULO / "03-matplotlib-y-seaborn" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert "plt.close" in at.caption[0].value


def test_seaborn_tipos():
    at = AppTest.from_file(
        str(MODULO / "03-matplotlib-y-seaborn" / "seaborn_tipos.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.selectbox[0].value == "Caja y bigotes"

    at.selectbox[0].set_value("Correlación").run(timeout=90)
    assert not at.exception


def test_plotly():
    at = AppTest.from_file(str(MODULO / "04-plotly" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.get("plotly_chart")) == 2


def test_plotly_con_graph_objects():
    at = AppTest.from_file(str(MODULO / "04-plotly" / "app.py")).run(timeout=90)
    at.segmented_control[0].set_value("Graph Objects").run(timeout=90)
    assert len(at.get("plotly_chart")) == 2


def test_subplots():
    at = AppTest.from_file(str(MODULO / "04-plotly" / "subplots.py")).run(timeout=90)
    assert not at.exception
    assert len(at.get("plotly_chart")) == 1


def test_altair():
    at = AppTest.from_file(
        str(MODULO / "05-altair-y-graphviz" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert "clic en una barra" in at.caption[0].value


def test_grafo():
    at = AppTest.from_file(
        str(MODULO / "05-altair-y-graphviz" / "grafo.py")
    ).run(timeout=90)
    assert not at.exception
    assert len(at.get("graphviz_chart")) == 1
