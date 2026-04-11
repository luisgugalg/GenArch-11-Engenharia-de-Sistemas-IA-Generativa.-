import streamlit as st
import pandas as pd

st.title("Lista de Compras")

if "itens" not in st.session_state:
    st.session_state.itens = []

# Formulário de cadastro
with st.form("cadastro"):
    nome = st.text_input("Nome do Produto")
    unidade = st.text_input("Unidade")
    qtd_prevista = st.number_input("Qtd Prevista", min_value=0.0)
    preco = st.number_input("Preço Estimado", min_value=0.0)

    submitted = st.form_submit_button("Adicionar")

    if submitted:
        item = {
            "nome": nome,
            "unidade": unidade,
            "qtd_prevista": qtd_prevista,
            "qtd_comprada": 0.0,
            "preco": preco
        }
        st.session_state.itens.append(item)

# Atualização
st.subheader("Itens")

for i, item in enumerate(st.session_state.itens):
    col1, col2, col3 = st.columns(3)

    with col1:
        item["qtd_comprada"] = st.number_input(
            f"Qtd Comprada - {item['nome']}",
            value=item["qtd_comprada"],
            key=f"qtd_{i}"
        )

    with col2:
        item["preco"] = st.number_input(
            f"Preço - {item['nome']}",
            value=item["preco"],
            key=f"preco_{i}"
        )

# Exibição
dados = []
for item in st.session_state.itens:
    total_prev = item["qtd_prevista"] * item["preco"]
    total_real = item["qtd_comprada"] * item["preco"]

    dados.append({
        "Produto": item["nome"],
        "Previsto": total_prev,
        "Real": total_real,
        "Diferença": total_real - total_prev
    })

if dados:
    df = pd.DataFrame(dados)
    st.dataframe(df)
