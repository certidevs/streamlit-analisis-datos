# Qué se ejecuta y qué se guarda

`app.py`: las ventas de un año con `@st.cache_data`. En el curso se empieza
sin el decorador, para ver que cada cambio tarda tres segundos; aquí está ya
con la caché puesta.

```bash
uv run streamlit run 02-datos-estado/01-ejecucion-cache/app.py
```
