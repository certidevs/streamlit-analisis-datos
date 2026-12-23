# Chat

`app.py`: la conversación con su historial y sus respuestas escritas a mano.

`flujo.py`: la misma conversación, con la respuesta que llega por fragmentos.

```bash
uv run streamlit run 08-multimedia-avanzado/02-chat/app.py
```

Ninguna de las dos llama a un modelo: la función `responder` devuelve texto
local. Ahí es donde iría tu proveedor si lo necesitaras.
