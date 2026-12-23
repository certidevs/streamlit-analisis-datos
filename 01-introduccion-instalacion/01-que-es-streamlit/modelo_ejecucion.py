import numpy as np
import streamlit as st

st.title("Generador de distribuciones")

n = st.slider("Número de muestras", 100, 10000, 1000)
media = st.number_input("Media", value=0.0)

# Estas líneas se recalculan en cada interacción, no solo al cambiar media.
rng = np.random.default_rng()
datos = rng.normal(media, 1, n)

st.line_chart(datos)
st.write(f"Media real: {datos.mean():.4f}, desviación: {datos.std():.4f}")
