import streamlit as st
from enum import Enum


class Direcao(Enum):
    CIMA = "cima"
    BAIXO = "baixo"
    DIREITA = "direita"
    ESQUERDA = "esquerda"


class Boneco:
    def __init__(self, nome):
        self.nome = nome
        self.posicao_x = 0
        self.posicao_y = 0
        self.direcao_atual = None

    def mover_cima(self):
        self.posicao_y += 1

    def mover_baixo(self):
        self.posicao_y -= 1

    def mover_direita(self):
        self.posicao_x += 1

    def mover_esquerda(self):
        self.posicao_x -= 1

    def atualizar_direcao(self, direcao):
        self.direcao_atual = direcao

    def mover(self):
        if self.direcao_atual == Direcao.CIMA:
            self.mover_cima()
        elif self.direcao_atual == Direcao.BAIXO:
            self.mover_baixo()
        elif self.direcao_atual == Direcao.DIREITA:
            self.mover_direita()
        elif self.direcao_atual == Direcao.ESQUERDA:
            self.mover_esquerda()


# Inicialização
if "boneco" not in st.session_state:
    st.session_state.boneco = Boneco("Boneco")

boneco = st.session_state.boneco

st.title("Boneco em Movimento")

st.write(f"Nome: {boneco.nome}")
st.write(f"Posição X: {boneco.posicao_x}")
st.write(f"Posição Y: {boneco.posicao_y}")
st.write(f"Direção Atual: {boneco.direcao_atual}")

col1, col2, col3 = st.columns(3)

with col2:
    if st.button("Cima"):
        boneco.atualizar_direcao(Direcao.CIMA)
        boneco.mover()

with col1:
    if st.button("Esquerda"):
        boneco.atualizar_direcao(Direcao.ESQUERDA)
        boneco.mover()

with col3:
    if st.button("Direita"):
        boneco.atualizar_direcao(Direcao.DIREITA)
        boneco.mover()

with col2:
    if st.button("Baixo"):
        boneco.atualizar_direcao(Direcao.BAIXO)
        boneco.mover()

st.success("Movimentação executada com sucesso.")
