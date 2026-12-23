# Módulo 8. Multimedia, chat y apariencia

Imagen, audio y vídeo; la conversación con respuestas escritas a mano; los
indicadores de progreso y los avisos que duran un momento; y el aspecto de la
app, con su tema y su configuración.

| Lección | Carpeta | Qué lleva |
|---|---|---|
| Multimedia | [`01-multimedia`](01-multimedia/) | `app.py` y `galeria.py` |
| Chat | [`02-chat`](02-chat/) | `app.py` y `flujo.py` |
| Progreso y avisos | [`03-progreso-y-avisos`](03-progreso-y-avisos/) | `app.py` y `etapas.py` |
| Temas y apariencia | [`04-temas-y-apariencia`](04-temas-y-apariencia/) | `app.py`, `paletas.py` y `.streamlit/config.toml` |

Al final del módulo hay un [`chuleta.md`](chuleta.md) con las funciones del
módulo y una carpeta [`practicas/`](practicas/) con dos prácticas nuevas y sus
soluciones en `practicas/soluciones/`.

Ejecutar una lección, desde la carpeta del repositorio:

```bash
uv run streamlit run 08-multimedia-avanzado/01-multimedia/app.py
```

**Ningún ejemplo de este repositorio llama a un modelo de lenguaje**, así que
ninguno gasta saldo: las respuestas del chat están escritas a mano y el flujo de
comprobación las usa tal cual. Para conectar un proveedor externo, sustituye la
función `responder` de `02-chat/app.py`.
