"""Pruebas con AppTest de las soluciones de las prácticas.

Las ejecuta la CI con `uv run pytest`. Las prácticas en sí se rellenan a
mano: la CI comprueba de que compilan; lo que se prueba aquí es su solución.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
M1 = RAIZ / "01-primera-aplicacion" / "practicas" / "soluciones"
M2 = RAIZ / "02-datos-estado" / "practicas" / "soluciones"
M3 = RAIZ / "03-entregar-aplicacion" / "practicas" / "soluciones"


def test_practica_1_m1_la_semana_por_canal():
    at = AppTest.from_file(str(M1 / "practica_1" / "app.py")).run(timeout=30)
    assert not at.exception
    assert at.metric[0].value == "2449 €"
    assert at.metric[1].value == "39"

    at.selectbox[0].set_value("Valencia").run(timeout=30)
    assert at.metric[0].value == "1268 €"
    assert at.metric[1].value == "20"


def test_practica_2_m1_los_indicadores_por_canal():
    at = AppTest.from_file(str(M1 / "practica_2" / "app.py")).run(timeout=30)
    assert not at.exception
    assert at.metric[0].label == "Ventas App"
    assert at.metric[0].value == "135.045 €"
    assert at.metric[0].delta == "+14 %"
    assert at.metric[1].value == "65.864 €"
    assert at.metric[2].label == "Ventas Web"
    assert at.metric[2].value == "267.492 €"
    assert at.metric[2].delta == "+21 %"
    assert len(at.dataframe) == 1


def test_practica_1_m2_la_lista_que_recuerda():
    at = AppTest.from_file(str(M2 / "practica_1" / "app.py")).run(timeout=30)
    assert not at.exception
    assert at.metric[0].value == "0"

    at.button[0].click().run(timeout=30)
    assert at.metric[0].value == "1"
    assert len(at.session_state["favoritos"]) == 1

    # La lista sobrevive al cambio de ciudad: vive en la sesión.
    at.selectbox[0].set_value("Valencia").run(timeout=30)
    assert at.metric[0].value == "1"

    at.button[1].click().run(timeout=30)
    assert at.metric[0].value == "0"


def test_practica_2_m2_la_hora_de_la_lectura():
    at = AppTest.from_file(str(M2 / "practica_2" / "app.py")).run(timeout=30)
    assert not at.exception
    hora_2024 = at.caption[0].value

    at.selectbox[0].set_value(2025).run(timeout=30)
    hora_2025 = at.caption[0].value
    assert hora_2025 != hora_2024, "2025 es una lectura nueva"

    at.selectbox[0].set_value(2024).run(timeout=30)
    assert at.caption[0].value == hora_2024, "2024 vuelve de la caché"


def test_practica_1_m3_el_error_que_se_entiende():
    at = AppTest.from_file(str(M3 / "practica_1" / "app.py")).run(timeout=30)
    assert not at.exception
    assert len(at.error) == 1
    assert "no_existe.csv" in at.error[0].value
    assert len(at.dataframe) == 0


def test_practica_2_m3_un_filtro_con_aviso():
    at = AppTest.from_file(str(M3 / "practica_2" / "app.py")).run(timeout=30)
    assert not at.exception
    assert at.metric[0].value == "866.688 €"
    assert at.metric[1].value == "6.043"

    at.multiselect[0].set_value(["Madrid"]).run(timeout=30)
    assert at.metric[0].value == "197.410 €"
    assert at.metric[1].value == "1.349"

    at.multiselect[0].set_value([]).run(timeout=30)
    assert len(at.metric) == 0
    assert "Elige al menos una ciudad" in at.info[0].value