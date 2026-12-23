"""Pruebas con AppTest de las aplicaciones del módulo 7.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección,
cambia un control y comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "07-estado-cache"


def test_estado_de_sesion():
    at = AppTest.from_file(str(MODULO / "01-estado-de-sesion" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.selectbox[0].value == "A Coruña"

    at.button[0].click().run(timeout=90)
    assert "Para revisar" in at.markdown[0].value

    at.selectbox[0].set_value("Madrid").run(timeout=90)
    assert "Para revisar" in at.markdown[0].value
    assert len(at.session_state["marcados"]) == 1


def test_estado_de_sesion_sin_estado():
    at = AppTest.from_file(
        str(MODULO / "01-estado-de-sesion" / "sin_estado.py")
    ).run(timeout=90)
    assert not at.exception
    assert len(at.session_state.get("marcados", [])) == 0


def test_llamadas_de_retorno():
    at = AppTest.from_file(str(MODULO / "02-llamadas-de-retorno" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "25.00 €"

    at.number_input[0].set_value(4).run(timeout=90)
    assert at.metric[0].value == "50.00 €"

    at.selectbox[0].set_value("App").run(timeout=90)
    assert len(at.session_state["historial"]) >= 1


def test_filtros_en_la_url():
    at = AppTest.from_file(str(MODULO / "02-llamadas-de-retorno" / "url.py")).run(timeout=90)
    assert not at.exception
    assert at.selectbox[0].value == "Web"
    assert "canal" in at.json[0].value


def test_formularios_sin_enviar():
    at = AppTest.from_file(str(MODULO / "03-formularios" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.metric) == 0
    assert "pulsa Aplicar" in at.info[0].value


def test_formularios_enviados():
    at = AppTest.from_file(str(MODULO / "03-formularios" / "app.py")).run(timeout=90)
    at.form_submit_button[0].click().run(timeout=90)
    assert at.success[0].value.startswith("Filtros aplicados a")
    assert at.metric[0].value == "7.145"


def test_formulario_anidado():
    at = AppTest.from_file(str(MODULO / "03-formularios" / "anidado.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "0"

    at.text_area[0].set_value("Se moja la lona")
    at.form_submit_button[0].click()
    at.run(timeout=90)
    assert at.success[0].value == "Aviso guardado en la sesión."
    assert at.metric[0].value == "1"


def test_fragmentos():
    at = AppTest.from_file(str(MODULO / "04-fragmentos-y-flujo" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "6.043"


def test_flujo():
    at = AppTest.from_file(str(MODULO / "04-fragmentos-y-flujo" / "flujo.py")).run(timeout=90)
    assert not at.exception
    assert "Elige una ciudad" in at.info[0].value

    at.selectbox[0].set_value("Madrid").run(timeout=90)
    assert len(at.info) == 0


def test_cache():
    at = AppTest.from_file(str(MODULO / "05-cache" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.selectbox[0].value == 2024
    assert at.metric[0].value == "5.735"


def test_recursos():
    at = AppTest.from_file(str(MODULO / "05-cache" / "recursos.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "12.638"


def test_limpiar_la_cache():
    at = AppTest.from_file(str(MODULO / "05-cache" / "limpiar.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "12.638"

    at.button[0].click().run(timeout=90)
    assert at.success[0].value.startswith("Caché vacía")
