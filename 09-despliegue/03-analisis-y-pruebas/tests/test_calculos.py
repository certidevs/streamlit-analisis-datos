from datetime import date

import pandas as pd

from calculos import devoluciones_por_canal, filtrar


def test_filtrar_deja_el_canal_y_el_rango():
    datos = pd.DataFrame({
        "canal": ["Web", "App", "Web"],
        "fecha": pd.to_datetime(["2025-01-10", "2025-01-11", "2025-03-01"]),
        "importe": [10.0, 20.0, 30.0],
    })
    resultado = filtrar(datos, ["Web"], (date(2025, 1, 1), date(2025, 1, 31)))
    assert resultado["importe"].tolist() == [10.0]


def test_devoluciones_por_canal_calcula_el_porcentaje():
    pedidos = pd.DataFrame({
        "canal": ["Web", "Web", "Web", "Web"],
        "pedido_id": [1, 2, 3, 4],
        "estado": ["Entregado", "Devuelto", "Entregado", "Entregado"],
    })
    tabla = devoluciones_por_canal(pedidos)
    assert tabla["% devueltos"].tolist() == [25.0]
