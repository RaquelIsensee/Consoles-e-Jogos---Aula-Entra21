import streamlit as st 
import requests 

tab1,tab2 = st.tabs(['Cadastrar Console', 'Cadastrar Jogos'])

st.title('Jogos e Consoles')

with tab1:
    with st.form('cadastrar-console'):
        nome = st.text_input('Nome do Console')
        fabricante = st.text_input('Fabricante')
        ano_lancamento = st.number_input('Ano lançamento', min_value=1970)
        cadastrar_console = st.form_submit_button('Cadastrar Console')
        
        if cadastrar_console:
            dados = {'nomeConsole': nome, 'fabricante': fabricante, 'anoLancamento': ano_lancamento}
            response = requests.post('http://127.0.0.1:5000/cadastrar/console', data=dados)

            if response.status_code == 201:
                st.success('Cadastrado')
            else: 
                st.error('Erro Fatal')

with tab2:
    st.write('Coming soon')
