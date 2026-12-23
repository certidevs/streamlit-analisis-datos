from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


@st.cache_data
def ventas() -> pd.DataFrame:
    return pd.read_csv(DATOS / "ventas.csv")


datos = ventas()

st.title("Tres gráficos de Seaborn")

tipo = st.selectbox(
    "Tipo de gráfico", ["Caja y bigotes", "Correlación", "Recuento por canal"]
)

fig, ax = plt.subplots(figsize=(8, 4))

if tipo == "Caja y bigotes":
    sns.boxplot(data=datos, x="categoria", y="importe", ax=ax)
    ax.set_title("Importe por categoría")
elif tipo == "Correlación":
    numericas = datos[["unidades", "precio", "descuento", "importe"]]
    sns.heatmap(numericas.corr(), annot=True, fmt=".2f", cmap="crest", ax=ax)
    ax.set_title("Correlación entre columnas numéricas")
else:
    sns.countplot(data=datos, x="canal", hue="categoria", ax=ax)
    ax.set_title("Líneas de venta por canal")
    ax.legend(fontsize=8)

st.pyplot(fig)
plt.close(fig)

st.caption("Seaborn dibuja la estadística; Matplotlib pone los títulos y los ejes.")
