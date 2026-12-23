# Conexiones a datos

`crear_base.py`: crea `brujula.duckdb` a partir del CSV de ventas. Ejecútalo una
vez antes de abrir las otras dos.

`buscar.py`: la consulta con parámetros, que aguanta un apóstrofo en lo que
escribe la persona.

`buscar_mal.py`: la misma consulta pegando el texto dentro, para ver cómo se
rompe.

```bash
uv run python 06-datos/04-conexiones-datos/crear_base.py
uv run streamlit run 06-datos/04-conexiones-datos/buscar.py
```

El fichero `brujula.duckdb` que se crea no se sube: `.gitignore` lo deja fuera.
