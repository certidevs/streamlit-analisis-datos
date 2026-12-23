# Módulo 6. Datos en la pantalla

Cómo se muestra y se toca un DataFrame: la tabla interactiva y su formato, el
editor con sus columnas de solo lectura, las tablas estáticas, los indicadores y
el JSON, y la conexión a una base de datos.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Tabla de datos | [`01-tabla-de-datos`](01-tabla-de-datos/) | `app.py` y `formato.py` |
| Editor de datos | [`02-editor-de-datos`](02-editor-de-datos/) | `app.py` y `filas.py` |
| Tablas, métricas y JSON | [`03-tablas-metricas-y-json`](03-tablas-metricas-y-json/) | `app.py` y `panel.py` |
| Conexiones a datos | [`04-conexiones-datos`](04-conexiones-datos/) | `crear_base.py`, `buscar.py` y `buscar_mal.py` |

Al final del módulo hay un [`chuleta.md`](chuleta.md) con las funciones del
módulo y una carpeta [`practicas/`](practicas/) con tres prácticas nuevas y sus
soluciones en `practicas/soluciones/`.

Ejecutar una lección, desde la carpeta del repositorio:

```bash
uv run streamlit run 06-datos/01-tabla-de-datos/app.py
```

Antes de abrir `04-conexiones-datos`, crea la base una vez:

```bash
uv run python 06-datos/04-conexiones-datos/crear_base.py
```
