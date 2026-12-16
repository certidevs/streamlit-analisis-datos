# streamlit-analisis-datos

Código, datos y prácticas del curso **Streamlit para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: la aplicación en el estado en que
la deja cada lección, ejecutable de principio a fin con los datos de Brújula,
pruebas con AppTest que se ejecutan solas y algún extra para practicar.
**No sustituye al curso**: las explicaciones, las capturas y los retos
evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con la extensión de Python. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code. Los datos no se suben al repositorio: se
descargan, porque son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Del cuaderno a la aplicación | 4 | [`01-primera-aplicacion`](01-primera-aplicacion/) |
| 2. Una aplicación rápida que recuerda | 4 | [`02-datos-estado`](02-datos-estado/) |
| 3. Entregar la aplicación | 3 | [`03-entregar-aplicacion`](03-entregar-aplicacion/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y la aplicación en
el estado en que la deja la lección. Cada `README` dice qué hay y cómo se
ejecuta; la explicación del tema está en la lección del curso.

### Módulo 1. Del cuaderno a la aplicación

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Tu primera aplicación con Streamlit | `01-primera-app` | `app.py` |
| Indicadores, tablas y gráficos | `02-indicadores-tablas` | `app.py` |
| Filtros que se entienden | `03-filtros` | `app.py` y `chuleta.md` |
| Ordenar la pantalla | `04-ordenar-pantalla` | `app.py` y `.streamlit/config.toml` |

Al final del módulo hay una carpeta [`practicas/`](01-primera-aplicacion/practicas/)
con dos prácticas nuevas y sus soluciones.

### Módulo 2. Una aplicación rápida que recuerda

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Qué se ejecuta y qué se guarda | `01-ejecucion-cache` | `app.py` |
| Recordar lo que hace el usuario | `02-estado-sesion` | `app.py` y `sin_estado.py` |
| Formularios y selección en gráficos | `03-formularios-seleccion` | `formulario.py` y `grafico.py` |
| Consultar una base de datos | `04-base-datos` | `crear_base.py`, `buscar.py` y `buscar_mal.py` |

Al final del módulo hay otra carpeta [`practicas/`](02-datos-estado/practicas/)
con dos prácticas nuevas y sus soluciones.

### Módulo 3. Entregar la aplicación

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Varias páginas que comparten filtros | `01-varias-paginas` | `app.py`, `datos.py`, `calculos.py` y `paginas/` |
| Probar la aplicación | `02-probar-app` | El proyecto con sus pruebas y `chuleta.md` |
| Publicar sin exponer datos | `03-publicar` | `Dockerfile` y `.dockerignore` |

Al final del módulo hay otra carpeta [`practicas/`](03-entregar-aplicacion/practicas/)
con dos prácticas nuevas y sus soluciones.

## Cómo se ejecuta el código

Cada lección es una aplicación de Streamlit. Desde la carpeta del repositorio:

```bash
uv run streamlit run 01-primera-aplicacion/01-primera-app/app.py
```

Streamlit escribe unas direcciones en la terminal y abre el navegador. Para
pararla, Ctrl+C en esa terminal.

Las pruebas se ejecutan con pytest, sin navegador:

```bash
uv run pytest -q
```

Detalles que conviene saber antes de ejecutar:

- **Las rutas de los datos.** Las apps de las lecciones buscan la carpeta
  `datos` dos niveles arriba de su fichero, con `Path(__file__).resolve().parents[2]`.
  Las de las prácticas usan la función `carpeta_datos()`, que sube hasta
  encontrarla. En tu proyecto `datos` está al lado de `app.py`.
- **La base de datos de la lección 4 del módulo 2.** Antes de abrir `buscar.py`
  o `buscar_mal.py`, crea la base una vez:
  `uv run python 02-datos-estado/04-base-datos/crear_base.py`. El fichero
  `brujula.duckdb` que produce no se sube: `.gitignore` lo deja fuera.
- **Las pruebas.** `tests/` prueba las apps de todas las lecciones con
  AppTest; `03-entregar-aplicacion/02-probar-app/tests/` son las pruebas que
  enseña la lección. Las prácticas, que se rellenan a mano, solo se comprueban
  de que compilan; lo que se prueba es su solución.

El flujo de comprobación está en
[`.github/workflows/comprobar.yml`](.github/workflows/comprobar.yml): instala
las bibliotecas, descarga los datos, comprueba que todo el código compila y
ejecuta todas las pruebas.

## Los datos: Brújula

Brújula es una tienda de material de montaña que no existe. Los datos son
inventados y van de enero de 2024 a diciembre de 2025. `datos/LEEME.txt`, que
trae el zip, explica qué hay en cada fichero.

| Fichero | Qué es |
|---|---|
| `ventas.csv` | Dos años de ventas, una fila por producto vendido |
| `ventas_semana.csv` | Una semana de ventas, una fila por producto vendido |
| `pedidos.csv` | Un pedido por fila: cliente, fecha, canal y estado |
| `clientes.csv` | Clientes: ciudad, fecha de alta y captación |
| `lineas_pedido.csv` | Los productos de cada pedido |
| `productos.csv` | Catálogo: categoría, precio y coste |
| `opiniones.csv` | Puntuación de 1 a 5 de algunos pedidos |
| `exportacion_pedidos.csv` | Una exportación sin limpiar, con sus errores |

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y el proyecto final del curso. Eso está en el
campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.