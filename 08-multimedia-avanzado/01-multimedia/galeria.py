import io
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas_semana.csv")
ciudades = (
    ventas.groupby("ciudad")["importe"].sum().sort_values(ascending=False).head(3).index
)

st.title("Una galería con su pie")

columnas = st.columns(3)
for columna, ciudad in zip(columnas, ciudades):
    de_la_ciudad = ventas[ventas["ciudad"] == ciudad]
    por_categoria = de_la_ciudad.groupby("categoria")["importe"].sum()

    fig, ax = plt.subplots(figsize=(3, 2))
    ax.bar(por_categoria.index, por_categoria.values, color="#1F77B4")
    ax.set_title(ciudad)
    ax.tick_params(labelsize=7)
    fig.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png")
    plt.close(fig)
    buffer.seek(0)

    with columna:
        st.image(
            buffer,
            caption=(
                f"{ciudad}: "
                f"{de_la_ciudad['importe'].sum():,.0f} €".replace(",", ".")
            ),
        )

st.download_button(
    "Descargar los datos de la galería",
    data=ventas.to_csv(index=False).encode("utf-8"),
    file_name="ventas_semana.csv",
    mime="text/csv",
)
