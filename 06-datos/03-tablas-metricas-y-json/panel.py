from pathlib import Path

import pandas as pd
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"


def euros(valor: float) -> str:
    return f"{valor:,.0f} €".replace(",", ".")


@st.cache_data
def datos() -> pd.DataFrame:
    ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
    ventas["anio"] = ventas["fecha"].dt.year
    return ventas


ventas = datos()
resumen = ventas.groupby("anio").agg(
    importe=("importe", "sum"),
    pedidos=("pedido_id", "nunique"),
    lineas=("importe", "size"),
)
resumen["ticket"] = resumen["importe"] / resumen["pedidos"]

actual, anterior = resumen.loc[2025], resumen.loc[2024]

st.set_page_config(page_title="Panel de Brújula", layout="wide")
st.title("Panel ejecutivo de ventas")


def cambio(actual_valor: float, anterior_valor: float) -> str:
    return f"{(actual_valor / anterior_valor - 1) * 100:+.1f} %"


fila1 = st.columns(4)
fila1[0].metric("Ventas", euros(actual["importe"]), cambio(actual["importe"], anterior["importe"]))
fila1[1].metric("Pedidos", f"{actual['pedidos']:,.0f}".replace(",", "."), cambio(actual["pedidos"], anterior["pedidos"]))
fila1[2].metric("Ticket medio", euros(actual["ticket"]), cambio(actual["ticket"], anterior["ticket"]))
fila1[3].metric("Líneas", f"{actual['lineas']:,.0f}".replace(",", "."), cambio(actual["lineas"], anterior["lineas"]))

st.divider()

col_grafico, col_tabla = st.columns([3, 2])
with col_grafico:
    por_mes = ventas[ventas["anio"] == 2025].groupby(
        ventas["fecha"].dt.to_period("M").dt.to_timestamp()
    )["importe"].sum()
    por_mes.index = por_mes.index.strftime("%m/%Y")
    st.line_chart(por_mes)

with col_tabla:
    st.dataframe(
        resumen.reset_index().round(2), hide_index=True, height="content"
    )

with st.expander("Cómo se calcula"):
    st.write(
        "Ventas suma el importe. Pedidos cuenta números de pedido distintos. "
        "El ticket medio divide una cifra entre la otra."
    )
