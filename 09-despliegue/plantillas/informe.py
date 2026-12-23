"""El resumen por canal y su texto, sin Streamlit dentro.

Copia este módulo a tu proyecto y úsalo desde tu app:

    from informe import resumen, informe_texto

    st.dataframe(resumen(ventas))
    st.code(informe_texto(ventas))
"""

from __future__ import annotations

import pandas as pd

COLUMNAS = ["canal", "importe", "pedidos", "ticket"]


def euros(valor: float) -> str:
    """Importe con separador de miles español y sin céntimos."""
    return f"{valor:,.0f} €".replace(",", ".")


def resumen(ventas: pd.DataFrame) -> pd.DataFrame:
    """Un DataFrame por canal, con su importe, sus pedidos y su ticket medio."""
    if ventas.empty:
        return pd.DataFrame(columns=COLUMNAS)

    por_canal = ventas.groupby("canal").agg(
        importe=("importe", "sum"), pedidos=("pedido_id", "nunique")
    )
    por_canal["ticket"] = por_canal["importe"] / por_canal["pedidos"]
    return (
        por_canal.reset_index()
        .sort_values("importe", ascending=False)
        .round(2)[COLUMNAS]
    )


def informe_texto(ventas: pd.DataFrame, titulo: str = "Resumen de ventas") -> str:
    """El mismo resumen, en texto, para un fichero o un correo."""
    lineas = [titulo, ""]
    for fila in resumen(ventas).itertuples(index=False):
        lineas.append(
            f"{fila.canal:<8} {euros(fila.importe):>12} "
            f"{fila.pedidos:>6} pedidos  ticket {euros(fila.ticket)}"
        )
    total = ventas["importe"].sum()
    lineas += ["", f"Total: {euros(total)}"]
    return "\n".join(lineas)
