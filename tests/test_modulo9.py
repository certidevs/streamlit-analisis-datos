"""Pruebas con AppTest de las aplicaciones del módulo 9.

Las ejecuta la CI con `uv run pytest`. Las de multipágina y las del proyecto con
pruebas se comprueban en su propia carpeta de pruebas.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MODULO = RAIZ / "09-despliegue"


def test_autenticacion_sin_configuracion():
    at = AppTest.from_file(str(MODULO / "02-autenticacion" / "app.py")).run(timeout=90)
    assert not at.exception
    assert "secrets.example.toml" in at.info[0].value


def test_login_simulado():
    at = AppTest.from_file(
        str(MODULO / "02-autenticacion" / "login_simulado.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.title[0].value == "Acceso al panel"
    assert len(at.text_input) == 1


def test_login_simulado_con_correo_malo():
    at = AppTest.from_file(
        str(MODULO / "02-autenticacion" / "login_simulado.py")
    ).run(timeout=90)
    at.text_input[0].set_value("nadie@ejemplo.es")
    at.button[0].click()
    at.run(timeout=90)
    assert "no está en la lista" in at.error[0].value


def test_app_de_despliegue():
    at = AppTest.from_file(
        str(MODULO / "04-despliegue-community-cloud" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "866.688 €"
    assert "Sin aviso configurado" in at.caption[0].value


def test_app_de_docker():
    at = AppTest.from_file(
        str(MODULO / "05-docker-y-componentes" / "app.py")
    ).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "866.688 €"
    assert len(at.selectbox) == 1


def test_el_dockerfile_y_el_readme_existen():
    carpeta = MODULO / "05-docker-y-componentes"
    assert (carpeta / "Dockerfile").exists()
    assert (carpeta / ".dockerignore").exists()
    assert "docker build" in (carpeta / "README.md").read_text(encoding="utf-8")
