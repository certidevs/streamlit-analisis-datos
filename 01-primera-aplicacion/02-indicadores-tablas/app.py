from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATOS = Path(__file__).resolve().parents[2] / "datos"  # la carpeta datos del repositorio

ventas = pd.read_csv(DATOS / "ventas.csv", parse_dates=["fecha"])
pedidos = pd.read_csv(DATOS / "pedidos.csv", parse_dates=["fecha"])
ventas["anio"] = ventas["fecha"].dt.year
ventas["mes"] = ventas["fecha"].dt.to_period("M").dt.to_timestamp()
pedidos["anio"] = pedidos["fecha"].dt.year

resumen = ventas.groupby("anio").agg(
    importe=("importe", "sum"),
    pedidos=("pedido_id", "nunique"),
)
resumen["gasto"] = resumen["importe"] / resumen["pedidos"]
devueltos = pedidos[pedidos["estado"] == "Devuelto"].groupby("anio").size()


def euros(valor):
    return f"{valor:,.0f} €".replace(",", ".")


def cambio(actual, anterior):
    return f"{(actual / anterior - 1) * 100:+.0f} %"


actual = resumen.loc[2025]
anterior = resumen.loc[2024]
ventas_2025 = ventas[ventas["anio"] == 2025]

st.title("Ventas de 2025 frente a 2024")

col1, col2, col3, col4 = st.columns(4)
col1.metric(
    "Ventas",
    euros(actual["importe"]),
    cambio(actual["importe"], anterior["importe"]),
    chart_data=ventas_2025.groupby("mes")["importe"].sum().tolist(),
    chart_type="line",
)
col2.metric(
    "Pedidos",
    f"{int(actual['pedidos']):,}".replace(",", "."),
    cambio(actual["pedidos"], anterior["pedidos"]),
)
col3.metric(
    "Gasto medio",
    euros(actual["gasto"]),
    cambio(actual["gasto"], anterior["gasto"]),
)
col4.metric(
    "Devoluciones",
    devueltos[2025],
    cambio(devueltos[2025], devueltos[2024]),
    delta_color="inverse",
)

st.subheader("Ventas por mes")
por_mes = ventas_2025.groupby("mes").agg(
    pedidos=("pedido_id", "nunique"),
    importe=("importe", "sum"),
).reset_index()
por_mes["cuota"] = por_mes["importe"] / por_mes["importe"].sum() * 100
por_mes["periodo"] = por_mes["mes"].dt.strftime("%m/%Y")
st.dataframe(
    por_mes,
    hide_index=True,
    height="content",
    column_order=["mes", "pedidos", "importe", "cuota"],
    column_config={
        "pedidos": st.column_config.NumberColumn("Pedidos"),
        "mes": st.column_config.DateColumn("Mes", format="MM/YYYY"),
        "importe": st.column_config.NumberColumn("Importe", format="%.0f €"),
        "cuota": st.column_config.ProgressColumn(
            "Parte del año", format="%.1f %%", min_value=0, max_value=100
        ),
    },
)

st.subheader("Evolución del importe")
st.line_chart(
    por_mes,
    x="periodo",
    y="importe",
    x_label="Mes",
    y_label="Importe (€)",
)

st.subheader("Ventas por categoría")
por_categoria = ventas_2025.groupby("categoria")["importe"].sum().reset_index()
fig = px.bar(
    por_categoria.sort_values("importe"),
    x="importe",
    y="categoria",
    orientation="h",
    labels={"importe": "Importe (€)", "categoria": ""},
)
st.plotly_chart(fig)