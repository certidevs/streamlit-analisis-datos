from datetime import date

import streamlit as st

from calculos import CANALES

paginas = [
    st.Page("paginas/ventas.py", title="Ventas", icon=":material/payments:", default=True),
    st.Page("paginas/clientes.py", title="Clientes", icon=":material/group:"),
    st.Page("paginas/devoluciones.py", title="Devoluciones", icon=":material/undo:"),
]
pagina = st.navigation(paginas)

if "canal" not in st.session_state:
    st.session_state["canal"] = CANALES
if "canal" in st.query_params:
    valores = st.query_params.get_all("canal")
    st.session_state["canal"] = [c for c in valores if c in CANALES]
    del st.query_params["canal"]

canales = st.segmented_control(
    "Canal",
    CANALES,
    selection_mode="multi",
    key="canal",
)
rango = st.date_input(
    "Fechas",
    value=(date(2024, 1, 1), date(2025, 12, 31)),
    min_value=date(2024, 1, 1),
    max_value=date(2025, 12, 31),
    key="rango",
)

if not canales or len(rango) != 2:
    st.info("Elige al menos un canal y un rango de fechas completo.")
    st.stop()

pagina.run()
