# Chuleta: estado, formularios y caché

Las funciones del módulo 7 en una tabla. La explicación de cada una está en las
lecciones del curso.

## Recordar

| Función | Qué hace |
|---|---|
| `if "marcados" not in st.session_state: st.session_state.marcados = []` | La lista se crea la primera vez y se conserva después |
| `st.session_state.marcados.append(producto)` | Cambia el estado dentro de un botón |
| `st.session_state.get("total", 0)` | Lee sin fallar si la clave aún no existe |
| `st.number_input("Cantidad", key="cantidad")` | Con `key`, el valor se puede leer y cambiar desde el estado |
| `st.session_state.pop("marcados", None)` | Borra la clave si existe, sin fallar la primera vez |

## Reaccionar

| Función | Qué hace |
|---|---|
| `st.slider("Cantidad", 1, 10, on_change=calcular)` | Ejecuta la función en el cambio, antes de dibujar |
| `st.button("Cargar", on_click=cargar, args=("web",))` | Pasa argumentos a la función de retorno |
| `st.rerun()` | Vuelve a ejecutar el script desde el principio |
| `st.stop()` | Corta la ejecución ahí, sin dibujar lo que falta |

## Enviar y agrupar

| Función | Qué hace |
|---|---|
| `with st.form("filtros"):` | Los controles no se ejecutan hasta pulsar el botón del formulario |
| `with st.form("filtros"): st.form_submit_button("Aplicar")` | El botón que envía; devuelve `True` en esa ejecución |
| `st.form("aviso", clear_on_submit=True)` | Deja los campos vacíos después de enviar |
| `@st.fragment(run_every="5s")` | Una parte de la app que se repite sola, sin rerun completo |
| `st.query_params["canal"] = canal` | Escribe un filtro en la dirección; `st.query_params.get("canal")` lo lee |

## No repetir trabajo

| Función | Qué hace |
|---|---|
| `@st.cache_data` | Guarda el resultado de la función; devuelve una copia |
| `@st.cache_data(ttl=60)` | La guarda un minuto y luego la recalcula |
| `@st.cache_resource` | Comparte el objeto, sin copiarlo: conexiones y modelos |
| `st.cache_data.clear()` | Vacía toda la caché de datos |
| `st.spinner("Cargando...")` | Un aviso mientras tarda la primera lectura |

## Tres reglas que ahorran errores

| Regla | Motivo |
|---|---|
| Lee el estado con `get(clave, valor_por_defecto)` | La primera ejecución aún no tiene la clave |
| El valor de un widget se lee de su `key`, no de la variable | Con `key`, el widget y el estado son la misma cosa |
| `cache_data` para datos, `cache_resource` para conexiones | Copiar una conexión la rompe; compartir un DataFrame la ensucia |
