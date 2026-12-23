from pathlib import Path

from streamlit.testing.v1 import AppTest

# En la lección la prueba usa AppTest.from_file("../app.py"); aquí la ruta se
# calcula desde este fichero para que la prueba pase desde cualquier carpeta.
APP = Path(__file__).resolve().parents[1] / "app.py"


def test_indicadores_con_solo_la_web():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    at.segmented_control(key="canal").set_value(["Web"]).run(timeout=30)
    assert at.metric[0].value == "489.198 €"
    assert at.metric[1].value == "3.380"


def test_sin_canal_no_hay_indicadores():
    at = AppTest.from_file(str(APP)).run(timeout=30)
    at.segmented_control(key="canal").set_value([]).run(timeout=30)
    assert len(at.metric) == 0
    assert "Elige al menos un canal" in at.info[0].value
