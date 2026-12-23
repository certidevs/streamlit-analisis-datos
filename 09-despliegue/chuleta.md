# Chuleta: páginas, sesión y despliegue

Las piezas del módulo 9 en una tabla. Las órdenes se ejecutan en la terminal;
el resto, dentro de la app.

## Varias páginas

| Pieza | Qué hace |
|---|---|
| `st.Page("paginas/ventas.py", title="Ventas", default=True)` | Declara una página y cuál se abre primero |
| `st.Page(inicio, title="Inicio")` | Una página que es una función, sin fichero |
| `st.navigation(paginas)` | Dibuja el menú y ejecuta la página elegida |
| `st.switch_page("paginas/ventas.py")` | Lleva a otra página desde el código |
| `st.session_state.get("canal", [])` | Lo que se comparte entre páginas, sin fallar la primera vez |

## Sesión

| Pieza | Qué hace |
|---|---|
| `st.user.is_logged_in` | Si hay sesión con el proveedor configurado |
| `st.login("google")` | Empieza el flujo con ese proveedor |
| `st.logout()` | Cierra la sesión |
| `if not st.user.is_logged_in: st.stop()` | El guard: sin sesión, la página no sigue |
| `st.secrets["auth"]["google"]["client_id"]` | Las credenciales, fuera del código |

## Pruebas

| Pieza | Qué hace |
|---|---|
| `uv run pytest -q` | Ejecuta todas las pruebas |
| `uv run pytest tests/test_app.py -q` | Solo un fichero |
| `AppTest.from_string("import streamlit as st").run()` | Ejecuta una app escrita en el propio test |
| `AppTest.from_file("app.py").run()` | Ejecuta la app de un fichero, sin navegador |
| `pythonpath = ["."]` en `pyproject.toml` | Permite importar los módulos del proyecto |

## Publicar

| Orden u opción | Qué hace |
|---|---|
| `streamlit run app.py --server.address 0.0.0.0 --server.headless true` | La app en la red local, sin navegador |
| `docker build -f Dockerfile -t panel .` | Construye la imagen |
| `docker run -p 8501:8501 -v "$(pwd)/datos:/app/datos" panel` | La ejecuta con los datos montados |
| `uv add "streamlit[auth]"` | Añade el inicio de sesión |
| `st.secrets["aviso"]` | Lee un secreto puesto en el panel de la nube |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Los secretos en el panel, nunca en el repositorio | Una clave subida se copia en minutos |
| La comprobación de sesión va antes de dibujar | Lo que se pinta antes del guard ya se ha enseñado |
| Un caso hecho a mano por función | Con datos reales, una prueba falla y no sabes por qué |
