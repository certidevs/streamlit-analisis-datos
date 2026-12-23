"""Pruebas con AppTest de las aplicaciones del módulo 2.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección y
comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "02-elementos-texto"


def test_titulos_y_encabezados():
    at = AppTest.from_file(
        str(MODULO / "01-titulos-y-encabezados" / "app.py")
    ).run(timeout=60)
    assert not at.exception
    assert at.title[0].value == "Ventas de la semana"
    assert len(at.caption) >= 2


def test_badges():
    at = AppTest.from_file(
        str(MODULO / "01-titulos-y-encabezados" / "badges.py")
    ).run(timeout=60)
    assert not at.exception
    assert at.title[0].value == "Etiquetas de estado"


def test_markdown_y_html():
    at = AppTest.from_file(str(MODULO / "02-markdown-y-html" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.title[0].value == "Texto con formato"
    assert len(at.markdown) >= 4


def test_tarjetas():
    at = AppTest.from_file(str(MODULO / "02-markdown-y-html" / "tarjetas.py")).run(
        timeout=60
    )
    assert not at.exception
    assert "8.717 €" in at.html[1].value


def test_codigo_y_formulas():
    at = AppTest.from_file(
        str(MODULO / "03-codigo-y-formulas" / "app.py")
    ).run(timeout=60)
    assert not at.exception
    assert [c.language for c in at.code[:3]] == ["python", "python", "sql"]


def test_formulas():
    at = AppTest.from_file(
        str(MODULO / "03-codigo-y-formulas" / "formulas.py")
    ).run(timeout=60)
    assert not at.exception
    assert len(at.latex) == 2


def test_documentacion():
    at = AppTest.from_file(
        str(MODULO / "03-codigo-y-formulas" / "documentacion.py")
    ).run(timeout=60)
    assert not at.exception
    assert at.metric[0].value == "8.717 €"
    assert at.metric[1].value == "141"


def test_mensajes_de_estado():
    at = AppTest.from_file(str(MODULO / "04-mensajes-de-estado" / "app.py")).run(
        timeout=60
    )
    assert at.success[0].value == "Todo ha ido bien."
    assert at.error[0].value == "No se ha podido leer el fichero ventas.csv."
    assert "importe" in at.exception[0].message


def test_avisos():
    at = AppTest.from_file(str(MODULO / "04-mensajes-de-estado" / "avisos.py")).run(
        timeout=60
    )
    assert at.success[0].value == "Los datos pasan los tres controles."
    assert "6.043" in at.caption[0].value
