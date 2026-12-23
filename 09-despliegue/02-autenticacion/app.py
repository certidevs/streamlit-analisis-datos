import streamlit as st

st.title("Bienvenido a la aplicación")

try:
    conectado = st.user.is_logged_in
except Exception:
    conectado = False
    configurado = False
else:
    configurado = True

if not configurado:
    st.info(
        "Sin configuración de auth: copia .streamlit/secrets.example.toml a "
        "secrets.toml o ejecuta login_simulado.py"
    )
elif not conectado:
    st.info("Inicia sesión para acceder al contenido.")
    if st.button("Entrar con Google", type="primary"):
        st.login("google")
else:
    st.success(f"Hola, {st.user.name or 'colega'}.")
    st.json({"email": st.user.email, "sub": st.user.sub})
    if st.button("Cerrar sesión"):
        st.logout()
