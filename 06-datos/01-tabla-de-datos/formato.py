from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

catalogo = pd.read_csv(DATOS / "productos.csv")
catalogo["margen"] = ((catalogo["precio"] - catalogo["coste"]) / catalogo["precio"]) * 100

catalogo = catalogo[["producto_id", "producto", "categoria", "precio", "coste", "margen"]]

st.title("Cada columna, a su tipo")

st.dataframe(
    catalogo,
    hide_index=True,
    column_config={
        "producto_id": st.column_config.NumberColumn("Código", format="%d"),
        "producto": st.column_config.TextColumn("Producto", width="medium"),
        "categoria": st.column_config.SelectboxColumn(
            "Categoría",
            options=sorted(catalogo["categoria"].unique()),
        ),
        "precio": st.column_config.NumberColumn("Precio", format="%.2f €"),
        "coste": st.column_config.NumberColumn("Coste", format="%.2f €"),
        "margen": st.column_config.ProgressColumn(
            "Margen", format="%.0f %%", min_value=0, max_value=100
        ),
    },
)

st.caption("El margen no está en el fichero: se calcula para enseñar ProgressColumn.")
