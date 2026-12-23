"""Pruebas con AppTest de las soluciones de las prácticas.

Las ejecuta la CI con `uv run pytest`. Las prácticas en sí se rellenan a mano:
la CI comprueba de que compilan; lo que se prueba aquí es su solución.
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

RAIZ = Path(__file__).resolve().parents[1]
M1 = RAIZ / "01-introduccion-instalacion" / "practicas" / "soluciones"
M2 = RAIZ / "02-elementos-texto" / "practicas" / "soluciones"
M3 = RAIZ / "03-widgets-entrada" / "practicas" / "soluciones"
M4 = RAIZ / "04-visualizacion" / "practicas" / "soluciones"
M5 = RAIZ / "05-layout" / "practicas" / "soluciones"
M6 = RAIZ / "06-datos" / "practicas" / "soluciones"
M7 = RAIZ / "07-estado-cache" / "practicas" / "soluciones"
M8 = RAIZ / "08-multimedia-avanzado" / "practicas" / "soluciones"
M9 = RAIZ / "09-despliegue" / "practicas" / "soluciones"


def test_practica_1_m1_el_panel_de_una_ciudad():
    at = AppTest.from_file(str(M1 / "practica_1" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.metric[0].value == "2.449 €"
    assert at.metric[1].value == "39"

    at.selectbox[0].set_value("Valencia").run(timeout=60)
    assert at.metric[0].value == "1.268 €"
    assert at.metric[1].value == "20"


def test_practica_2_m1_el_panel_de_dos_anos():
    at = AppTest.from_file(str(M1 / "practica_2" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.metric[0].value == "866.688 €"
    assert at.metric[1].value == "6.043"
    assert at.metric[2].value == "143 €"
    assert len(at.dataframe) == 1


def test_practica_1_m2_el_informe_de_la_semana():
    at = AppTest.from_file(str(M2 / "practica_1" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.title[0].value == "Informe de la semana"
    assert "141" in at.caption[0].value
    assert at.success[0].value == "Datos cargados: 141 líneas."
    assert len(at.dataframe[0].value) == 141


def test_practica_2_m2_la_ficha_del_importe():
    at = AppTest.from_file(str(M2 / "practica_2" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.title[0].value == "Cómo se calcula el importe"
    assert len(at.latex) == 1
    assert "importe" in at.code[0].value
    assert at.info[0].value.startswith("Comprueba")


def test_practica_1_m3_el_boton_que_recuerda():
    at = AppTest.from_file(str(M3 / "practica_1" / "app.py")).run(timeout=60)
    assert not at.exception
    assert len(at.metric) == 0
    assert at.button[1].disabled

    at.button[0].click().run(timeout=60)
    assert not at.button[1].disabled
    at.button[1].click().run(timeout=60)
    assert at.metric[0].value == "2.449 €"
    assert at.metric[1].value == "39"

    at.selectbox[0].set_value("Valencia").run(timeout=60)
    at.button[1].click().run(timeout=60)
    assert at.metric[0].value == "1.268 €"


def test_practica_2_m3_el_buscador_de_productos():
    at = AppTest.from_file(str(M3 / "practica_2" / "app.py")).run(timeout=60)
    assert not at.exception
    assert "36 productos" in at.markdown[0].value
    assert len(at.dataframe[0].value) == 36

    at.text_input[0].set_value("Mochila").run(timeout=60)
    assert len(at.dataframe[0].value) == 3

    at.number_input[0].set_value(100.0).run(timeout=60)
    assert len(at.dataframe[0].value) == 1

    at.number_input[0].set_value(500.0).run(timeout=60)
    assert "No hay productos" in at.warning[0].value


def test_practica_3_m3_los_filtros_del_panel():
    at = AppTest.from_file(str(M3 / "practica_3" / "app.py")).run(timeout=60)
    assert not at.exception
    assert at.metric[0].value == "489.198 €"
    assert at.metric[1].value == "3.380"

    at.multiselect[0].set_value(["Mochilas"]).run(timeout=60)
    assert at.metric[0].value == "73.107 €"
    assert at.metric[1].value == "976"

    at.selectbox[0].set_value("Todos").run(timeout=60)
    assert at.metric[0].value == "132.926 €"
    assert at.metric[1].value == "1.748"

    at.slider[0].set_value(400).run(timeout=60)
    assert len(at.metric) == 0
    assert "no queda ninguna línea" in at.warning[0].value

def test_practica_1_m4_la_evolucion_y_el_reparto():
    at = AppTest.from_file(str(M4 / "practica_1" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "51.151 €"
    assert len(at.get("vega_lite_chart")) == 2
    assert "07/2025" in at.caption[0].value


def test_practica_2_m4_la_figura_de_matplotlib():
    at = AppTest.from_file(str(M4 / "practica_2" / "app.py")).run(timeout=90)
    assert not at.exception
    assert "6 barras" in at.caption[0].value


def test_practica_3_m4_el_grafico_que_cambia_de_columna():
    at = AppTest.from_file(str(M4 / "practica_3" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.get("plotly_chart")) == 1
    assert at.caption[0].value == "Total: 866.688 €"

    at.segmented_control[0].set_value("unidades").run(timeout=90)
    assert at.caption[0].value == "Total: 16.688 unidades"


def test_practica_1_m5_el_panel_en_dos_columnas():
    at = AppTest.from_file(str(M5 / "practica_1" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "197.410 €"
    assert at.metric[1].value == "2.843"

    at.multiselect[0].set_value([]).run(timeout=90)
    assert len(at.metric) == 0
    assert "Marca al menos una ciudad" in at.warning[0].value


def test_practica_2_m5_las_pestanas_del_detalle():
    at = AppTest.from_file(str(M5 / "practica_2" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "8.717 €"
    assert at.metric[1].value == "141"
    assert len(at.get("tabs")) == 2
    assert len(at.dataframe[0].value) == 141


def test_practica_1_m6_el_catalogo_con_su_formato():
    at = AppTest.from_file(str(M6 / "practica_1" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.dataframe[0].value) == 36

    at.selectbox[0].set_value("Mochilas").run(timeout=90)
    assert len(at.dataframe[0].value) == 5

    at.text_input[0].set_value("Peñalara").run(timeout=90)
    assert len(at.dataframe[0].value) == 2

    at.text_input[0].set_value("Botas").run(timeout=90)
    assert len(at.dataframe[0].value) == 0
    assert at.caption[0].value == "0 filas."


def test_practica_2_m6_el_editor_con_columna_protegida():
    at = AppTest.from_file(str(M6 / "practica_2" / "app.py")).run(timeout=90)
    assert not at.exception
    assert "Sin cambios" in at.caption[0].value


def test_practica_3_m6_buscar_en_el_csv_con_sql():
    at = AppTest.from_file(str(M6 / "practica_3" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.metric[0].value == "3"

    at.text_input[0].set_value("Mochila").run(timeout=90)
    assert at.metric[0].value == "3"

    at.text_input[0].set_value(",").run(timeout=90)
    assert at.metric[0].value == "0"


def test_practica_1_m7_la_lista_que_sobrevive():
    at = AppTest.from_file(str(M7 / "practica_1" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.caption[0].value == "0 marcados."

    at.button[0].click().run(timeout=90)
    assert at.caption[0].value == "1 marcados."

    at.selectbox[0].set_value("Madrid").run(timeout=90)
    assert at.caption[0].value == "1 marcados."

    at.button[1].click().run(timeout=90)
    at.run(timeout=90)
    assert at.caption[0].value == "0 marcados."


def test_practica_2_m7_los_filtros_que_se_envian():
    at = AppTest.from_file(str(M7 / "practica_2" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.metric) == 0
    assert "pulsa Aplicar" in at.info[0].value

    at.form_submit_button[0].click()
    at.run(timeout=90)
    assert at.metric[0].value == "7.145"
    assert at.metric[1].value == "489.198 €"

    at.slider[0].set_value(200)
    at.form_submit_button[0].click()
    at.run(timeout=90)
    assert at.metric[0].value == "369"
    assert at.metric[1].value == "94.741 €"


def test_practica_3_m7_la_cache_que_se_nota():
    at = AppTest.from_file(str(M7 / "practica_3" / "app.py")).run(timeout=120)
    assert not at.exception
    assert at.metric[0].value == "6.903"
    primera = at.caption[0].value

    at.selectbox[0].set_value(2024).run(timeout=120)
    assert at.metric[0].value == "5.735"
    assert at.caption[0].value != primera, "2024 es una lectura nueva"

    at.selectbox[0].set_value(2025).run(timeout=120)
    assert at.caption[0].value == primera, "2025 vuelve de la caché"

    at.button[0].click().run(timeout=120)
    at.selectbox[0].set_value(2024).run(timeout=120)
    assert at.caption[0].value != primera


def test_practica_1_m8_el_progreso_y_el_aviso():
    at = AppTest.from_file(str(M8 / "practica_1" / "app.py")).run(timeout=90)
    assert not at.exception
    assert len(at.progress) == 0
    assert len(at.button) == 2

    at.button[0].click().run(timeout=90)
    assert at.success[0].value == "Resumen listo: 6 categorías."


def test_practica_2_m8_el_chat_de_la_tienda():
    at = AppTest.from_file(str(M8 / "practica_2" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.caption[0].value == "0 mensajes en la conversación."

    at.chat_input[0].set_value("¿Qué canal vende más?")
    at.run(timeout=90)
    assert "Web" in at.session_state["mensajes"][1]["content"]
    assert at.caption[0].value == "2 mensajes en la conversación."

    at.chat_input[0].set_value("ciudad")
    at.run(timeout=90)
    assert "Madrid" in at.session_state["mensajes"][3]["content"]

    at.chat_input[0].set_value("adiós")
    at.run(timeout=90)
    assert at.session_state["mensajes"][5]["content"] == "Pregunta por canal o por ciudad."


def test_practica_1_m9_el_panel_privado():
    at = AppTest.from_file(str(M9 / "practica_1" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.title[0].value == "Acceso al panel"
    assert len(at.text_input) == 1

    at.text_input[0].set_value("ana@ejemplo.es")
    at.button[0].click()
    at.run(timeout=90)
    assert at.title[0].value == "Panel privado"

    at.button[0].click()
    at.run(timeout=90)
    assert at.title[0].value == "Acceso al panel"


def test_practica_2_m9_el_resumen_por_canal():
    at = AppTest.from_file(str(M9 / "practica_2" / "app.py")).run(timeout=90)
    assert not at.exception
    assert at.selectbox[0].value == "Web"
    assert at.metric[0].value == "489.198 €"
    assert at.metric[1].value == "3.380"
    assert at.metric[2].value == "145 €"
    assert len(at.download_button) == 1

    at.selectbox[0].set_value("Tienda").run(timeout=90)
    assert at.metric[0].value == "123.631 €"
    assert at.metric[2].value == "138 €"
