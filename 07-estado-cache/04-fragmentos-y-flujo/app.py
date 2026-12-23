from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])

st.title("Resumen de pedidos")
st.metric("Pedidos registrados", f"{ventas['pedido_id'].nunique():,}".replace(",", "."))

if "actualizaciones" not in st.session_state:
    st.session_state.actualizaciones = 0


@st.fragment(run_every="5s")
def reloj() -> None:
    st.session_state.actualizaciones += 1
    st.caption(f"Lectura número {st.session_state.actualizaciones}, cada cinco segundos.")


reloj()

canal = st.selectbox("Canal", ["Todos", "Web", "App", "Tienda"], key="canal")
st.bar_chart(
    ventas[ventas["canal"] == canal].groupby("categoria")["importe"].sum()
    if canal != "Todos"
    else ventas.groupby("categoria")["importe"].sum()
)

st.caption("Cambiar el canal no vuelve a ejecutar el fragmento: solo el script.")
