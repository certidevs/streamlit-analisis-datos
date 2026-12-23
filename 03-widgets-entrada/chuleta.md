# Chuleta: los widgets y lo que devuelven

Cada widget devuelve el valor que necesita el código, no lo que se ve en la
pantalla. La explicación de cada uno está en las lecciones del curso.

## Botones y enlaces

| Widget | Qué devuelve |
|---|---|
| `st.button("Generar informe")` | `True` solo en la ejecución del clic |
| `st.button("Analizar", disabled=True)` | Un botón gris que no se puede pulsar |
| `st.download_button("Descargar", data=b"a,b\n", file_name="datos.csv")` | No devuelve nada; ofrece el fichero |
| `st.link_button("Documentación", "https://docs.streamlit.io")` | Un enlace que sale de la app |
| `st.page_link("https://docs.streamlit.io", label="Documentación")` | Un enlace; a otra página de la app se enlaza con su ruta, en el módulo 9 |

## Escribir

| Widget | Qué devuelve |
|---|---|
| `st.text_input("Producto")` | El texto escrito, y `""` si está vacío |
| `st.text_input("Contraseña", type="password")` | El texto, sin mostrarse en pantalla |
| `st.text_area("Nota", height=80)` | Varias líneas; `max_chars` corta al llegar al límite |
| `st.number_input("Edad", 0, 120, 25)` | Un número; `step` marca de cuánto en cuánto |
| `st.date_input("Desde", value=date(2024, 1, 1))` | Una fecha; con `value=(a, b)` devuelve una tupla |
| `st.time_input("Hora", value=time(9, 0))` | Una hora, con `strftime` la escribes como quieras |
| `st.file_uploader("Sube un CSV", type=["csv"])` | El fichero o `None`; `accept_multiple_files=True` da una lista |

## Elegir

| Widget | Qué devuelve |
|---|---|
| `st.selectbox("Ciudad", sorted(df["ciudad"].unique()))` | La opción elegida, un valor suelto |
| `st.multiselect("Canales", ["Web", "App"], default=["Web"])` | Una lista; vacía si no se marca ninguna |
| `st.radio("Vista", ["Gráfico", "Tabla"], horizontal=True)` | La opción elegida, en horizontal y con `captions` |
| `st.pills("Estado", ["Abierto", "Cerrado"])` | Un valor; `selection_mode="multi"` da una lista |
| `st.segmented_control("Escala", ["Día", "Mes"], default="Mes")` | Un valor o una lista, según `selection_mode` |
| `st.slider("Líneas", 10, 500, 100)` | Un número; con `value=(a, b)` devuelve una tupla |
| `st.select_slider("Tamaño", ["XS", "S", "M"], value="M")` | Una de las opciones, sobre una escala |
| `st.checkbox("Mostrar la tabla", value=True)` | `True` o `False` |
| `st.toggle("Modo avanzado")` | `True` o `False`, con el aspecto de interruptor |
| `st.color_picker("Color", "#FF4B4B")` | Un color en hexadecimal |
| `st.feedback("stars")` | Un número de 0 a 4; la estrella primera es la 0 |

## Dos reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Comprueba el valor antes de usarlo (`if not canales or len(rango) != 2`) | Un control a medio elegir devuelve menos valores de los que el código espera |
| Dale un `key` distinto a cada widget igual | Dos selectores sin `key` comparten estado y se pisan |
| Lo que hay que recordar entre ejecuciones, en `st.session_state` | El valor de un widget se pierde si la app se reinicia |
