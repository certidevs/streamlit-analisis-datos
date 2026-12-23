"""Pruebas con AppTest de las aplicaciones del módulo 8.

Las ejecuta la CI con `uv run pytest`. Cada prueba carga la app de su lección,
cambia un control y comprueba lo que se ve en la página, sin abrir el navegador.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "08-multimedia-avanzado"


def test_multimedia():
    at = AppTest.from_file(str(MODULO / "01-multimedia" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.image) == 1
    assert at.select_slider[0].value == 440


def test_galeria():
    at = AppTest.from_file(str(MODULO / "01-multimedia" / "galeria.py")).run(timeout=90)
    assert not at.exception
    assert len(at.image) == 3
    assert len(at.download_button) == 1


def test_chat_con_historial():
    at = AppTest.from_file(str(MODULO / "02-chat" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.title[0].value == "Asistente de análisis"

    at.chat_input[0].set_value("¿Qué canal vende más?")
    at.run(timeout=90)
    assert len(at.session_state["mensajes"]) == 2
    assert "Web" in at.session_state["mensajes"][1]["content"]


def test_chat_con_respuesta_de_reserva():
    at = AppTest.from_file(str(MODULO / "02-chat" / "app.py")).run(timeout=90)
    at.chat_input[0].set_value("hola")
    at.run(timeout=90)
    assert "canal" in at.session_state["mensajes"][1]["content"]


def test_chat_por_fragmentos():
    at = AppTest.from_file(str(MODULO / "02-chat" / "flujo.py")).run(timeout=90)
    assert not at.exception
    assert at.title[0].value == "La respuesta que llega por partes"


def test_progreso_y_avisos():
    at = AppTest.from_file(str(MODULO / "03-progreso-y-avisos" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.button) == 2
    assert len(at.progress) == 0


def test_progreso_al_pulsar():
    at = AppTest.from_file(str(MODULO / "03-progreso-y-avisos" / "app.py")).run(timeout=90)
    at.button[0].click().run(timeout=90)
    assert at.success[0].value == "Datos cargados."


def test_etapas():
    at = AppTest.from_file(str(MODULO / "03-progreso-y-avisos" / "etapas.py")).run(timeout=90)
    assert not at.exception
    assert "866.688 €" in at.caption[0].value


def test_tema():
    at = AppTest.from_file(str(MODULO / "04-temas-y-apariencia" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "866.688 €"

    at.segmented_control[0].set_value("dark").run(timeout=90)
    assert "dark" in at.caption[0].value or "dark" in str(at.session_state["tema"])


def test_paletas():
    at = AppTest.from_file(str(MODULO / "04-temas-y-apariencia" / "paletas.py")).run(timeout=90)
    assert not at.exception
    assert at.selectbox[0].value == "Brújula"

    at.selectbox[0].set_value("Pizarra").run(timeout=90)
    assert "#37474F" in at.caption[0].value
