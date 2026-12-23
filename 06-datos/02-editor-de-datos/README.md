# Editor de datos

`app.py`: la tabla editable, con el precio y la categoría a su tipo y el código
en solo lectura.

`filas.py`: filas que se añaden y se borran, y los cambios guardados en el
estado de la sesión.

```bash
uv run streamlit run 06-datos/02-editor-de-datos/app.py
```

Los cambios del editor son de la sesión: no escriben el CSV del repositorio.
