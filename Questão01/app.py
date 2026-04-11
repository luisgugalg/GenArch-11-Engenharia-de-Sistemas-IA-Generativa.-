import streamlit as st
from datetime import date

# Inicialização do estado
if "contas" not in st.session_state:
    st.session_state.contas = []

def render_cadastro():
    st.header("Cadastro de Conta de Luz")

    with st.form("form_conta"):
        data_leitura = st.date_input("Data da Leitura")
        numero_leitura = st.number_input("Número da Leitura", min_value=0)
        kw_gasto = st.number_input("kW Gasto", min_value=0.0)
        valor_pagar = st.number_input("Valor a Pagar", min_value=0.0)
        data_pagamento = st.date_input("Data do Pagamento")
        media_consumo = st.number_input("Média de Consumo", min_value=0.0)

        submitted = st.form_submit_button("Cadastrar")

        if submitted:
            if kw_gasto <= 0 or valor_pagar <= 0 or media_consumo <= 0:
                st.error("Valores devem ser positivos.")
            else:
                conta = {
                    "data_leitura": data_leitura,
                    "numero_leitura": numero_leitura,
                    "kw_gasto": kw_gasto,
                    "valor_pagar": valor_pagar,
                    "data_pagamento": data_pagamento,
                    "media_consumo": media_consumo
                }
                st.session_state.contas.append(conta)
                st.success("Conta cadastrada com sucesso!")

def render_lista():
    st.header("Contas Cadastradas")
    if st.session_state.contas:
        st.table(st.session_state.contas)
    else:
        st.info("Nenhuma conta cadastrada.")

def calcular_maior_consumo():
    return max(st.session_state.contas, key=lambda x: x["kw_gasto"])

def calcular_menor_consumo():
    return min(st.session_state.contas, key=lambda x: x["kw_gasto"])

def render_indicadores():
    st.header("Indicadores de Consumo")

    if len(st.session_state.contas) > 0:
        maior = calcular_maior_consumo()
        menor = calcular_menor_consumo()

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Maior Consumo (kW)", maior["kw_gasto"])
            st.write(f"Mês: {maior['data_leitura'].month}")

        with col2:
            st.metric("Menor Consumo (kW)", menor["kw_gasto"])
            st.write(f"Mês: {menor['data_leitura'].month}")
    else:
        st.info("Cadastre dados para visualizar indicadores.")

def main():
    st.title("Sistema de Conta de Luz")

    render_cadastro()
    render_lista()
    render_indicadores()

if __name__ == "__main__":
    main()
