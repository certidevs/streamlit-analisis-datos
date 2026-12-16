# Recordar lo que hace el usuario

`app.py`: la lista de productos marcados vive en `st.session_state` y
sobrevive al cambio de ciudad. `sin_estado.py` es la versión de antes: la
lista se pierde en cada ejecución.

```bash
uv run streamlit run 02-datos-estado/02-estado-sesion/app.py
```
