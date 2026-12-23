import streamlit as st

api_key = st.secrets["api_key"]
db_password = st.secrets.db_password

db_host = st.secrets["database"]["host"]
db_user = st.secrets.database.user

if "api_key" in st.secrets:
    st.write("API key configurada.")
