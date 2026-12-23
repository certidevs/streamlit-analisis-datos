"""Comprueba que las prácticas sin resolver fallan con un mensaje claro.

Las soluciones se prueban en `test_practicas.py`. Aquí se mira lo contrario:
cada `practica_N/app.py` se ejecuta y tiene que parar avisando de que falta un
TODO, con su línea y su fichero a la vista.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
MENSAJE = "Falta resolver un TODO de esta práctica"


def practicas() -> list[Path]:
    return sorted(RAIZ.glob("*/practicas/practica_*/app.py"))


def test_hay_practicas_que_comprobar():
    assert len(practicas()) >= 18


def test_cada_practica_sin_resolver_avisa():
    for app in practicas():
        at = AppTest.from_file(str(app), default_timeout=60).run()
        assert at.exception, f"{app} se ejecutó sin avisar de los TODO"
        assert MENSAJE in at.exception[0].message, f"{app} avisa sin claridad"
