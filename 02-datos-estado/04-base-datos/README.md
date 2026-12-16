# Consultar una base de datos

`crear_base.py` crea `brujula.duckdb` a partir del CSV de ventas. `buscar.py`
consulta con parámetros, un hueco `?` para el texto de la persona.
`buscar_mal.py` pega el texto dentro de la consulta y se rompe con un
apóstrofo, a propósito.

```bash
uv run python 02-datos-estado/04-base-datos/crear_base.py
uv run streamlit run 02-datos-estado/04-base-datos/buscar.py
```
