# Chuleta: multimedia, chat y apariencia

Las funciones del módulo 8 en una tabla. La explicación de cada una está en las
lecciones del curso.

## Imagen, audio y vídeo

| Función | Qué hace |
|---|---|
| `st.image(imagen, caption="Ventas por día")` | Una imagen; acepta rutas, bytes, PIL y URLs |
| `st.image(imagen, width="stretch")` | La imagen al ancho de su columna |
| `st.audio(sonido, format="audio/wav")` | Un reproductor; `sonido` puede ser un `bytes` |
| `st.video("https://example.com/demo.mp4", format="video/mp4")` | Un vídeo de un fichero o de una URL |
| `st.balloons()` | Un efecto de celebración, para pruebas |

Un visor de PDF con `st.pdf` pide un componente aparte: `uv add streamlit-pdf`.
Las filas usan `imagen`, unos bytes de PNG, y `sonido`, unos bytes de WAV.

## Conversación

| Función | Qué hace |
|---|---|
| `with st.chat_message("user"): st.write(texto)` | Un mensaje con su rol y su avatar |
| `st.chat_input("Pregunta algo")` | El campo de abajo; devuelve el texto o `None` |
| `if pregunta := st.chat_input("..."):` | Captura la pregunta solo cuando se envía |
| `st.write_stream(["una ", "otra "])` | Escribe por partes y devuelve el texto completo |
| `st.session_state.mensajes.append({"role": "user", ...})` | Guarda el mensaje para volver a pintarlo |

## Avisar que algo va pasando

| Función | Qué hace |
|---|---|
| `barra = st.progress(0, text="Leyendo")` | Una barra; `barra.progress(0.5)` la mueve, `barra.empty()` la quita |
| `with st.spinner("Calculando"):` | Un aviso mientras tarda el bloque |
| `st.toast("Guardado")` | Un aviso que se cierra solo |
| `with st.status("Calculando", expanded=True) as estado:` | Una operación por etapas; `estado.update(label=..., state="complete")` |
| `st.balloons()` | Globos, para celebrar una entrega |

## El aspecto

| Función u opción | Qué hace |
|---|---|
| `st.set_page_config(page_title="Panel", layout="wide")` | Título, ancho y estado de la barra lateral |
| `st.logo(imagen)` | Un logotipo arriba de la barra lateral |
| `st.html('<div style="color: #2E7D32;">texto</div>')` | Estilo en lo que escribes tú |
| `[theme] primaryColor = "#2E7D32"` | En `config.toml`, el color de los widgets |
| `st.segmented_control("Tema", ["light", "dark"])` | Un cambio de tema que se ve al momento |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| El historial del chat vive en `st.session_state` | Sin él, los mensajes anteriores desaparecen al rerun |
| Los ficheros de audio y vídeo van en el repo o en una URL | Streamlit no los inventa ni los baja |
| El tema va en `config.toml` si es fijo, en la app si se cambia | Dos fuentes de verdad para el mismo color se contradicen |
