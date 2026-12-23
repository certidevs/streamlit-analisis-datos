import pandas as pd
import streamlit as st

st.title("Subir un fichero")

archivo = st.file_uploader("Sube un CSV", type=["csv"])

if archivo is not None:
    datos = pd.read_csv(archivo)
    st.success(f"{archivo.name}: {len(datos)} filas y {len(datos.columns)} columnas.")
    st.dataframe(datos.head(20), hide_index=True)

st.divider()

st.subheader("Varios ficheros a la vez")
archivos = st.file_uploader(
    "Sube dos CSV o más", type=["csv"], accept_multiple_files=True
)

if archivos:
    tablas = []
    for subido in archivos:
        tabla = pd.read_csv(subido)
        tabla["origen"] = subido.name
        tablas.append(tabla)
    combinado = pd.concat(tablas, ignore_index=True)
    st.write(f"{len(archivos)} ficheros, {len(combinado)} filas en total.")
    st.dataframe(combinado.head(20), hide_index=True)
else:
    st.caption("Sin ficheros, la app solo muestra este aviso.")
