import streamlit as st 
import requests 

tabela_consoles = requests.get('http://127.0.0.1:5000/consoles').json()
st.title('Jogos')
st.dataframe(tabela_consoles)

