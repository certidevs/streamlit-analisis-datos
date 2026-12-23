from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"

ventas = pd.read_csv(DATOS / "ventas.csv")
por_categoria = ventas.groupby("categoria")["importe"].sum().sort_values()

st.title("Una figura de Matplotlib")

fig, ax = plt.subplots(figsize=(8, 4))
barras = ax.barh(por_categoria.index, por_categoria.values / 1000, color="#1F77B4")
ax.bar_label(barras, fmt="%.0f", padding=3)
ax.set_xlabel("Importe (miles de €)")
ax.set_title("Ventas por categoría")
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

st.pyplot(fig)
plt.close(fig)

st.caption("st.pyplot(fig) pinta la figura; plt.close(fig) libera la memoria.")
