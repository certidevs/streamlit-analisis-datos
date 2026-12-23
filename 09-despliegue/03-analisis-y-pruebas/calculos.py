import pandas as pd

CANALES = ["Web", "App", "Tienda"]


def filtrar(datos, canales, rango):
    desde, hasta = rango
    por_canal = datos["canal"].isin(canales)
    por_fecha = datos["fecha"].dt.date.between(desde, hasta)
    return datos[por_canal & por_fecha]


def ventas_por_mes(ventas):
    return ventas.set_index("fecha")["importe"].resample("MS").sum()


def pedidos_por_ciudad(pedidos):
    return (
        pedidos.groupby("ciudad")
        .agg(pedidos=("pedido_id", "count"), clientes=("cliente_id", "nunique"))
        .sort_values("pedidos", ascending=False)
        .reset_index()
    )


def devoluciones_por_canal(pedidos):
    tabla = (
        pedidos.assign(devuelto=pedidos["estado"].eq("Devuelto"))
        .groupby("canal")
        .agg(pedidos=("pedido_id", "count"), devueltos=("devuelto", "sum"))
        .reset_index()
    )
    tabla["% devueltos"] = (tabla["devueltos"] / tabla["pedidos"] * 100).round(1)
    return tabla
