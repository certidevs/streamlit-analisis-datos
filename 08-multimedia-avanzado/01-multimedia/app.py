import io
import math
import struct
import wave
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


@st.cache_data
def grafica() -> io.BytesIO:
    """La gráfica de la semana, en memoria, como la espera st.image."""
    ventas = pd.read_csv(DATOS / "ventas_semana.csv")
    por_dia = ventas.groupby("fecha")["importe"].sum()

    fig, ax = plt.subplots(figsize=(6, 3))
    ax.plot(por_dia.index, por_dia.values, marker="o", color="#1F77B4")
    ax.set_title("Ventas por día")
    ax.set_ylabel("Importe (€)")
    fig.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format="png")
    plt.close(fig)
    buffer.seek(0)
    return buffer


@st.cache_data
def tono(hz: int = 440, duracion: float = 1.0) -> bytes:
    """Un tono en memoria, para enseñar st.audio sin un fichero de audio."""
    muestras = [
        int(32767 * math.sin(2 * math.pi * hz * tiempo / 8000))
        for tiempo in range(int(8000 * duracion))
    ]
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as audio:
        audio.setnchannels(1)
        audio.setsampwidth(2)
        audio.setframerate(8000)
        audio.writeframes(struct.pack(f"<{len(muestras)}h", *muestras))
    return buffer.getvalue()


st.title("Imagen y audio en la app")

st.subheader("Una imagen generada con Matplotlib")
st.image(grafica(), caption="Ventas de la semana, dibujadas en la propia app.")

st.subheader("Un audio generado en memoria")
frecuencia = st.select_slider("Frecuencia", [220, 440, 880], value=440)
st.audio(tono(frecuencia), format="audio/wav")

st.caption("st.image y st.audio aceptan bytes, rutas y URLs.")
