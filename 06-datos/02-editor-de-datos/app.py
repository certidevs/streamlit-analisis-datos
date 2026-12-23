from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

productos = pd.read_csv(DATOS / "productos.csv")

st.title("Editar el catálogo")

editado = st.data_editor(
    productos,
    hide_index=True,
    num_rows="fixed",
    column_config={
        "producto_id": st.column_config.NumberColumn(
            "Código", disabled=True, format="%d"
        ),
        "producto": st.column_config.TextColumn("Producto", required=True),
        "categoria": st.column_config.SelectboxColumn(
            "Categoría", options=sorted(productos["categoria"].unique())
        ),
        "precio": st.column_config.NumberColumn("Precio", format="%.2f €", min_value=0.0),
        "coste": st.column_config.NumberColumn("Coste", format="%.2f €", disabled=True),
    },
)

if editado.equals(productos):
    st.caption("Sin cambios: la tabla está como se leyó del fichero.")
else:
    cambiados = (editado != productos).any(axis=1).sum()
    st.info(f"Hay {cambiados} filas modificadas en esta sesión.")
    st.dataframe(editado.head(10), hide_index=True)
