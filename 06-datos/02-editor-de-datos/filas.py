from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

productos = pd.read_csv(DATOS / "productos.csv").head(10)

if "catalogo" not in st.session_state:
    st.session_state.catalogo = productos.copy()

st.title("Añadir y quitar filas")

editado = st.data_editor(
    st.session_state.catalogo,
    hide_index=True,
    num_rows="dynamic",
    column_config={
        "producto_id": st.column_config.NumberColumn("Código", format="%d"),
        "precio": st.column_config.NumberColumn("Precio", format="%.2f €"),
    },
)

guardar, descartar = st.columns(2)
if guardar.button("Guardar cambios"):
    st.session_state.catalogo = editado
    st.success("Guardado en la sesión.")
if descartar.button("Descartar"):
    st.session_state.catalogo = productos.copy()
    st.info("Vuelto al fichero.")

st.caption(f"{len(st.session_state.catalogo)} filas en la sesión.")
