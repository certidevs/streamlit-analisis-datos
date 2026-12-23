# Chuleta: pruebas con pytest y AppTest

Lo visto en la lección de pruebas, con el proyecto de esta carpeta.

## Ejecutar las pruebas

| Orden | Qué hace |
|---|---|
| `uv run pytest -q` | Ejecuta todas las pruebas; un punto por cada una que pasa |
| `uv run pytest tests/test_app.py -q` | Solo un fichero |
| `uv run pytest -q -k web` | Solo las pruebas cuyo nombre contiene `web` |

## Escribir una prueba

| Pieza | Qué es |
|---|---|
| `def test_...():` | Una prueba: una función con `assert` dentro |
| `assert resultado == esperado` | La comprobación; si falla, pytest muestra la diferencia |
| Un caso hecho a mano | Pocas filas que se pueden calcular de cabeza |
| `pythonpath = ["."]` en `pyproject.toml` | Permite importar los módulos del proyecto |

## Probar la aplicación con AppTest

| Orden | Qué hace |
|---|---|
| `at = AppTest.from_file("app.py")` | Carga la aplicación |
| `at.run(timeout=30)` | La ejecuta; el `timeout` da margen a la primera ejecución |
| `at.selectbox[0].set_value("Valencia")` | Cambia un control sin navegador |
| `at.segmented_control(key="canal").set_value(["Web"])` | Cambia un control con clave |
| `at.button[0].click()` | Pulsa un botón |
| `at.run()` después de cada cambio | Vuelve a ejecutar la app, como un clic |
| `at.metric[0].value` | Lo que muestra un indicador |
| `at.info[0].value`, `at.error[0].value` | Los mensajes en la página |
| `at.exception` | Vacío si la app no ha fallado |
| `at.session_state["marcados"]` | Lo que la app recuerda de la sesión |
| `len(at.metric) == 0` | Exige que no se dibuje nada |

## Lo que una prueba no ve

| Cosa | Dónde se comprueba |
|---|---|
| El aspecto: solapes, recortes, desbordes | En la aplicación, con los ojos |
| Que el CSV exista al ejecutar las pruebas | Descárgalo antes: `uv run python datos/descargar.py` |
