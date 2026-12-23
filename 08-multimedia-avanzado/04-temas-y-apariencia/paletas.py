import streamlit as st

PALETAS = {
    "Brújula": {"primaryColor": "#2E7D32", "backgroundColor": "#FFFFFF"},
    "Terracota": {"primaryColor": "#C1440E", "backgroundColor": "#FFF8F0"},
    "Pizarra": {"primaryColor": "#37474F", "backgroundColor": "#F5F5F5"},
}

st.title("Tres paletas")

nombre = st.selectbox("Paleta", list(PALETAS), key="paleta")
colores = PALETAS[nombre]

st.caption(f"Color principal: {colores['primaryColor']}, fondo: {colores['backgroundColor']}")

st.html(
    f"""
<div style="display: flex; gap: 12px;">
    <div style="flex: 1; background: {colores['primaryColor']}; color: white;
                padding: 16px; border-radius: 8px; text-align: center;">{nombre}</div>
    <div style="flex: 1; background: {colores['backgroundColor']}; color: #262730;
                padding: 16px; border-radius: 8px; text-align: center;
                border: 1px solid #dddddd;">Fondo</div>
</div>
"""
)

st.caption(
    "Los colores de config.toml se aplican a toda la app; estos, solo a lo que "
    "escribes tú."
)
