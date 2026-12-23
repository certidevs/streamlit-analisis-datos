# streamlit-analisis-datos

Código, datos y prácticas del curso **Streamlit para análisis de datos** de
[CertiDevs](https://certidevs.com/itinerarios/data-analytics/), uno de los
repositorios que acompañan a la carrera de Data Analytics.

Aquí está el material de trabajo del curso: la aplicación en el estado en que la
deja cada lección, ejecutable de principio a fin con los datos de Brújula,
pruebas con AppTest que se ejecutan solas, chuletas y algún extra para
practicar. **No sustituye al curso**: las explicaciones, las capturas y los
retos evaluables están en el campus.

## Cómo empezar

Necesitas [uv](https://docs.astral.sh/uv/) y [VS Code](https://code.visualstudio.com/)
con la extensión de Python. Desde esta carpeta:

```bash
# Crea el entorno y baja Python y las bibliotecas
uv sync

# Descarga y descomprime los datos de Brújula en datos/
uv run python datos/descargar.py
```

Abre la carpeta en VS Code. Los datos no se suben al repositorio: se descargan,
porque son grandes y siempre salen iguales.

## Qué hay dentro

| Módulo | Lecciones | Carpeta |
|---|---|---|
| 1. Introducción e instalación | 4 | [`01-introduccion-instalacion`](01-introduccion-instalacion/) |
| 2. Elementos de texto | 4 | [`02-elementos-texto`](02-elementos-texto/) |
| 3. Widgets de entrada | 5 | [`03-widgets-entrada`](03-widgets-entrada/) |
| 4. Visualización | 5 | [`04-visualizacion`](04-visualizacion/) |
| 5. Layout | 4 | [`05-layout`](05-layout/) |
| 6. Datos | 4 | [`06-datos`](06-datos/) |
| 7. Estado y caché | 5 | [`07-estado-cache`](07-estado-cache/) |
| 8. Multimedia y chat | 4 | [`08-multimedia-avanzado`](08-multimedia-avanzado/) |
| 9. Entregar la aplicación | 5 | [`09-despliegue`](09-despliegue/) |

Cada lección es una carpeta `NN-nombre` con su `README.md` y el código de la
lección. Cada `README` dice qué hay y cómo se ejecuta; la explicación del tema
está en la lección del curso.

### 1. Introducción e instalación

| Lección | Carpeta |
|---|---|
| Qué es Streamlit y cuándo usarlo | [`01-que-es-streamlit`](01-introduccion-instalacion/01-que-es-streamlit/) |
| Preparar el entorno de trabajo | [`02-instalar-el-entorno`](01-introduccion-instalacion/02-instalar-el-entorno/) |
| Crear la primera app con Streamlit | [`03-tu-primera-aplicacion`](01-introduccion-instalacion/03-tu-primera-aplicacion/) |
| Ejecutar y ajustar la aplicación | [`04-ejecucion-y-configuracion`](01-introduccion-instalacion/04-ejecucion-y-configuracion/) |

### 2. Elementos de texto

| Lección | Carpeta |
|---|---|
| Poner títulos y secciones en pantalla | [`01-titulos-y-encabezados`](02-elementos-texto/01-titulos-y-encabezados/) |
| Escribir textos con formato | [`02-markdown-y-html`](02-elementos-texto/02-markdown-y-html/) |
| Mostrar código y fórmulas | [`03-codigo-y-formulas`](02-elementos-texto/03-codigo-y-formulas/) |
| Mostrar avisos y mensajes al usuario | [`04-mensajes-de-estado`](02-elementos-texto/04-mensajes-de-estado/) |

### 3. Widgets de entrada

| Lección | Carpeta |
|---|---|
| Añadir botones y acciones | [`01-botones`](03-widgets-entrada/01-botones/) |
| Pedir texto, números y fechas | [`02-entradas-de-texto-y-numero`](03-widgets-entrada/02-entradas-de-texto-y-numero/) |
| Crear listas de opciones | [`03-selectores`](03-widgets-entrada/03-selectores/) |
| Ajustar valores con controles visuales | [`04-sliders-y-conmutadores`](03-widgets-entrada/04-sliders-y-conmutadores/) |
| Subir archivos, fotos y audio | [`05-carga-de-archivos`](03-widgets-entrada/05-carga-de-archivos/) |

### 4. Visualización

| Lección | Carpeta |
|---|---|
| Crear gráficos rápidos con datos | [`01-graficos-nativos`](04-visualizacion/01-graficos-nativos/) |
| Mostrar datos en mapas | [`02-mapas`](04-visualizacion/02-mapas/) |
| Usar gráficos de Python en la app | [`03-matplotlib-y-seaborn`](04-visualizacion/03-matplotlib-y-seaborn/) |
| Crear gráficos interactivos | [`04-plotly`](04-visualizacion/04-plotly/) |
| Crear gráficos declarativos y diagramas | [`05-altair-y-graphviz`](04-visualizacion/05-altair-y-graphviz/) |

### 5. Layout

| Lección | Carpeta |
|---|---|
| Distribuir contenido en columnas | [`01-columnas`](05-layout/01-columnas/) |
| Organizar contenido en pestañas | [`02-pestanas-y-expanders`](05-layout/02-pestanas-y-expanders/) |
| Crear un panel lateral de navegación | [`03-barra-lateral`](05-layout/03-barra-lateral/) |
| Agrupar contenido y abrir ventanas | [`04-contenedores-y-dialogos`](05-layout/04-contenedores-y-dialogos/) |

### 6. Datos

| Lección | Carpeta |
|---|---|
| Mostrar tablas interactivas | [`01-tabla-de-datos`](06-datos/01-tabla-de-datos/) |
| Editar datos desde la aplicación | [`02-editor-de-datos`](06-datos/02-editor-de-datos/) |
| Mostrar tablas, métricas y JSON | [`03-tablas-metricas-y-json`](06-datos/03-tablas-metricas-y-json/) |
| Conectar la app a bases de datos | [`04-conexiones-datos`](06-datos/04-conexiones-datos/) |

### 7. Estado y caché

| Lección | Carpeta |
|---|---|
| Recordar información entre acciones | [`01-estado-de-sesion`](07-estado-cache/01-estado-de-sesion/) |
| Reaccionar a cambios del usuario | [`02-llamadas-de-retorno`](07-estado-cache/02-llamadas-de-retorno/) |
| Enviar formularios completos | [`03-formularios`](07-estado-cache/03-formularios/) |
| Actualizar solo partes de la app | [`04-fragmentos-y-flujo`](07-estado-cache/04-fragmentos-y-flujo/) |
| Acelerar la app reutilizando resultados | [`05-cache`](07-estado-cache/05-cache/) |

### 8. Multimedia y chat

| Lección | Carpeta |
|---|---|
| Mostrar imágenes, audio y vídeo | [`01-multimedia`](08-multimedia-avanzado/01-multimedia/) |
| Crear una interfaz de chat | [`02-chat`](08-multimedia-avanzado/02-chat/) |
| Mostrar progreso y notificaciones | [`03-progreso-y-avisos`](08-multimedia-avanzado/03-progreso-y-avisos/) |
| Personalizar el tema y el aspecto | [`04-temas-y-apariencia`](08-multimedia-avanzado/04-temas-y-apariencia/) |

### 9. Entregar la aplicación

| Lección | Carpeta |
|---|---|
| Crear una app con varias páginas | [`01-aplicaciones-multipagina`](09-despliegue/01-aplicaciones-multipagina/) |
| Añadir inicio de sesión | [`02-autenticacion`](09-despliegue/02-autenticacion/) |
| Probar la aplicación | [`03-analisis-y-pruebas`](09-despliegue/03-analisis-y-pruebas/) |
| Publicar la app en Streamlit Cloud | [`04-despliegue-community-cloud`](09-despliegue/04-despliegue-community-cloud/) |
| Preparar despliegues avanzados | [`05-docker-y-componentes`](09-despliegue/05-docker-y-componentes/) |

## Extras para practicar y llevarse

Cada módulo termina con su carpeta `practicas/`: prácticas nuevas, distintas de
las de la lección y de sus retos, con el enunciado al principio y las
comprobaciones al final que fallan hasta que las resuelves. Su solución está en
`soluciones/`, y las prueban AppTest.

| Módulo | Prácticas | Además |
|---|---|---|
| 1. Introducción e instalación | [`practicas/`](01-introduccion-instalacion/practicas/) | [`chuleta.md`](01-introduccion-instalacion/chuleta.md) |
| 2. Elementos de texto | [`practicas/`](02-elementos-texto/practicas/) | [`chuleta.md`](02-elementos-texto/chuleta.md) |
| 3. Widgets de entrada | [`practicas/`](03-widgets-entrada/practicas/) | [`chuleta.md`](03-widgets-entrada/chuleta.md) |
| 4. Visualización | [`practicas/`](04-visualizacion/practicas/) | [`chuleta.md`](04-visualizacion/chuleta.md) |
| 5. Layout | [`practicas/`](05-layout/practicas/) | [`chuleta.md`](05-layout/chuleta.md) |
| 6. Datos | [`practicas/`](06-datos/practicas/) | [`chuleta.md`](06-datos/chuleta.md) |
| 7. Estado y caché | [`practicas/`](07-estado-cache/practicas/) | [`chuleta.md`](07-estado-cache/chuleta.md) |
| 8. Multimedia y chat | [`practicas/`](08-multimedia-avanzado/practicas/) | [`chuleta.md`](08-multimedia-avanzado/chuleta.md) |
| 9. Entregar la aplicación | [`practicas/`](09-despliegue/practicas/) | [`chuleta.md`](09-despliegue/chuleta.md) y [`plantillas/`](09-despliegue/plantillas/) |

## Cómo se ejecuta el código

Cada lección es una aplicación de Streamlit. Desde la carpeta del repositorio:

```bash
uv run streamlit run 01-introduccion-instalacion/03-tu-primera-aplicacion/app.py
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
  encontrarla.
- **La base de datos del módulo 6.** Antes de abrir `buscar.py` o `buscar_mal.py`,
  créala una vez: `uv run python 06-datos/04-conexiones-datos/crear_base.py`. El
  fichero `brujula.duckdb` que produce no se sube.
- **El inicio de sesión del módulo 9.** `02-autenticacion/app.py` enseña el patrón
  y `login_simulado.py` se puede ejecutar sin configurar un proveedor.
- **Las pruebas.** `tests/` prueba las apps de las lecciones y las soluciones de
  las prácticas con AppTest; `09-despliegue/03-analisis-y-pruebas/tests/` son las
  pruebas que enseña la lección. Las prácticas, que se rellenan a mano, solo se
  comprueban de que compilan.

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

## Lo que cuesta dinero y lo que no

Ningún ejemplo de este repositorio llama a un modelo de lenguaje, así que
ninguno gasta saldo: el chat del módulo 8 responde con texto escrito a mano y
las pruebas usan esa misma respuesta. Si conectas un proveedor, hazlo en la
función `responder` de `08-multimedia-avanzado/02-chat/app.py` y ejecuta esa app
a mano: el flujo de GitHub no la llama.

## Lo que no está aquí

Las lecciones del curso, sus vídeos y sus capturas; los retos evaluables, con
sus plantillas y sus soluciones; y los proyectos finales del curso. Eso está en
el campus, en el [itinerario de Data Analytics](https://certidevs.com/itinerarios/data-analytics/).

## Licencia

El código se publica con la licencia [MIT](LICENSE), titular CertiDevs. Úsalo,
cópialo y adáptalo.
