import streamlit as st
import pandas as pd
from datetime import date

# Inicialização do estado
if "gastos" not in st.session_state:
    st.session_state.gastos = []

# Função de validação
def validar_valor(valor):
    try:
        valor = float(valor)
        return valor > 0
    except:
        return False

# Função de cadastro
def adicionar_gasto(data, valor, tipo, forma):
    gasto = {
        "data": data,
        "valor": valor,
        "tipo": tipo,
        "forma": forma,
        "mes": data.month
    }
    st.session_state.gastos.append(gasto)

# Sidebar - Formulário
st.sidebar.title("Cadastro de Gasto")

data = st.sidebar.date_input("Data", value=date.today())
valor = st.sidebar.text_input("Valor")
tipo = st.sidebar.selectbox("Tipo", ["Alimentação", "Transporte", "Lazer", "Outros"])
forma = st.sidebar.selectbox("Forma de Pagamento", ["Dinheiro", "Cartão", "PIX"])

if st.sidebar.button("Adicionar"):
    if validar_valor(valor):
        adicionar_gasto(data, float(valor), tipo, forma)
        st.sidebar.success("Gasto adicionado!")
    else:
        st.sidebar.error("Valor inválido!")

# Dashboard
st.title("Dashboard de Gastos")

if st.session_state.gastos:
    df = pd.DataFrame(st.session_state.gastos)

    total_mensal = df["valor"].sum()
    total_por_tipo = df.groupby("tipo")["valor"].sum()
    total_por_forma = df.groupby("forma")["valor"].sum()

    st.subheader("Total Mensal")
    st.write(total_mensal)

    st.subheader("Total por Tipo")
    st.bar_chart(total_por_tipo)

    st.subheader("Total por Forma de Pagamento")
    st.bar_chart(total_por_forma)

    st.subheader("Lista de Gastos")
    st.dataframe(df)

else:
    st.info("Nenhum gasto registrado.")
