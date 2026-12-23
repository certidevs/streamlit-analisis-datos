import streamlit as st

st.title("Tarjetas con HTML")

st.html(
    """
<div style="
    background-color: #F0F2F6;
    border-left: 4px solid #FF4B4B;
    padding: 16px 20px;
    border-radius: 4px;
    margin: 8px 0;
">
    <h4 style="margin: 0 0 8px 0; color: #FF4B4B;">Revisar antes de publicar</h4>
    <p style="margin: 0;">
        Las ventas de la semana suman 8.717 € en 141 líneas.
    </p>
</div>
"""
)

st.html(
    """
<div style="display: flex; gap: 16px; margin: 16px 0;">
    <div style="flex: 1; background: #E8F4FD; padding: 16px; border-radius: 8px; text-align: center;">
        <div style="font-size: 2em; font-weight: bold; color: #1F77B4;">141</div>
        <div style="color: #666; font-size: 0.9em;">Líneas de venta</div>
    </div>
    <div style="flex: 1; background: #E8F8F5; padding: 16px; border-radius: 8px; text-align: center;">
        <div style="font-size: 2em; font-weight: bold; color: #2CA02C;">8.717 €</div>
        <div style="color: #666; font-size: 0.9em;">Importe</div>
    </div>
</div>
"""
)

st.caption("El HTML de st.html se muestra sin ejecutar scripts; el de Markdown pide unsafe_allow_html.")
