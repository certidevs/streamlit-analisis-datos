# Estado de sesión

`app.py`: la lista de productos marcados, que sobrevive al cambio de ciudad
porque vive en `st.session_state`.

`sin_estado.py`: la misma app sin estado. Marca un producto y cambia de ciudad:
la lista se vacía.

```bash
uv run streamlit run 07-estado-cache/01-estado-de-sesion/app.py
```
