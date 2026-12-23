import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"

color_linea = st.color_picker("Color de la línea", "#FF4B4B")
color_relleno = st.color_picker("Color del relleno", "#1F77B4")
ancho = st.slider("Ancho de la línea", 1, 6, 2)

ventas = pd.read_csv(DATOS / "ventas_semana.csv")

x = np.arange(len(ventas))
y = ventas["importe"].to_numpy()

fig, ax = plt.subplots(figsize=(10, 3))
ax.fill_between(x, y, alpha=0.3, color=color_relleno)
ax.plot(x, y, color=color_linea, linewidth=ancho)
ax.set_title("Importe de cada línea de venta")
ax.set_xlabel("Línea")
ax.set_ylabel("Importe (€)")
st.pyplot(fig)

st.caption(f"Línea {color_linea}, relleno {color_relleno}.")
