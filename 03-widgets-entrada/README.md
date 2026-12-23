# Módulo 3. Widgets de entrada

Cómo se recoge lo que escribe y lo que elige quien usa la app: botones, campos
de texto y de número, selectores, deslizantes y conmutadores, y la carga de
archivos. Cada widget devuelve un valor; el código de la lección lo usa para
filtrar los datos de Brújula.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Botones | [`01-botones`](01-botones/) | `app.py` y `descargas.py` |
| Entradas de texto y número | [`02-entradas-de-texto-y-numero`](02-entradas-de-texto-y-numero/) | `app.py` |
| Selectores | [`03-selectores`](03-selectores/) | `app.py` y `filtros.py` |
| Sliders y conmutadores | [`04-sliders-y-conmutadores`](04-sliders-y-conmutadores/) | `app.py` y `grafico_color.py` |
| Carga de archivos | [`05-carga-de-archivos`](05-carga-de-archivos/) | `app.py` y `valoraciones.py` |

Al final del módulo hay un [`chuleta.md`](chuleta.md) con lo que devuelve cada
widget y una carpeta [`practicas/`](practicas/) con tres prácticas nuevas y sus
soluciones en `practicas/soluciones/`.

Ejecutar una lección, desde la carpeta del repositorio:

```bash
uv run streamlit run 03-widgets-entrada/03-selectores/app.py
```
