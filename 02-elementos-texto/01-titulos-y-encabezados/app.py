from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


def euros(valor: float) -> str:
    return f"{valor:,.0f} €".replace(",", ".")


st.set_page_config(page_title="Ventas de la semana", layout="wide")

ventas = pd.read_csv(DATOS / "ventas_semana.csv")

st.title("Ventas de la semana")

st.header("Resumen", divider="blue", anchor="resumen")
st.subheader("Qué suma la semana")
st.caption("Fuente: datos de la tienda Brújula.")
st.write(f"La semana suma {euros(ventas['importe'].sum())} en {len(ventas)} líneas.")

st.header("Detalle por ciudad", divider="blue")
por_ciudad = ventas.groupby("ciudad")["importe"].sum().sort_values(ascending=False)
for ciudad, importe in por_ciudad.items():
    st.text(f"{ciudad:<12} {euros(importe):>12}")

st.divider()
st.space("medium")
st.caption("Un título por página y el resto por niveles: así se recorre la pantalla.")
