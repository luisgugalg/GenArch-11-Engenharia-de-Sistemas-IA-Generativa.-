import streamlit as st
from dataclasses import dataclass, field
from typing import List, Dict, Optional


@dataclass
class Produto:
    nome: str
    valor_unitario: float


@dataclass
class ItemComanda:
    produto_nome: str
    quantidade: int
    valor_unitario: float

    def calcular_subtotal(self) -> float:
        return self.quantidade * self.valor_unitario


@dataclass
class Comanda:
    numero: int
    itens: List[ItemComanda] = field(default_factory=list)
    finalizada: bool = False

    def adicionar_item(self, novo_item: ItemComanda) -> None:
        for item in self.itens:
            if item.produto_nome == novo_item.produto_nome:
                item.quantidade += novo_item.quantidade
                return
        self.itens.append(novo_item)

    def editar_item(self, produto_nome: str, nova_quantidade: int) -> bool:
        for item in self.itens:
            if item.produto_nome == produto_nome:
                item.quantidade = nova_quantidade
                return True
        return False

    def remover_item(self, produto_nome: str) -> bool:
        for i, item in enumerate(self.itens):
            if item.produto_nome == produto_nome:
                del self.itens[i]
                return True
        return False

    def calcular_total(self) -> float:
        return sum(item.calcular_subtotal() for item in self.itens)

    def finalizar(self) -> None:
        self.finalizada = True


def inicializar_estado() -> None:
    if "produtos" not in st.session_state:
        st.session_state.produtos: Dict[str, Produto] = {}

    if "comandas" not in st.session_state:
        st.session_state.comandas: Dict[int, Comanda] = {}


def formatar_moeda(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def cadastrar_produto(nome: str, valor_unitario: float) -> str:
    nome = nome.strip()

    if not nome:
        return "O nome do produto deve ser informado."

    if valor_unitario <= 0:
        return "O valor unitário deve ser maior que zero."

    if nome in st.session_state.produtos:
        return "Já existe um produto cadastrado com esse nome."

    st.session_state.produtos[nome] = Produto(nome=nome, valor_unitario=valor_unitario)
    return "Produto cadastrado com sucesso."


def criar_comanda(numero: int) -> str:
    if numero <= 0:
        return "O número da comanda deve ser maior que zero."

    if numero in st.session_state.comandas:
        return "Já existe uma comanda com esse número."

    st.session_state.comandas[numero] = Comanda(numero=numero)
    return "Comanda criada com sucesso."


def obter_comanda(numero: int) -> Optional[Comanda]:
    return st.session_state.comandas.get(numero)


def adicionar_item_comanda(numero_comanda: int, produto_nome: str, quantidade: int) -> str:
    comanda = obter_comanda(numero_comanda)

    if comanda is None:
        return "Comanda não encontrada."

    if comanda.finalizada:
        return "Não é possível alterar uma comanda finalizada."

    if produto_nome not in st.session_state.produtos:
        return "Produto não encontrado."

    if quantidade <= 0:
        return "A quantidade deve ser maior que zero."

    produto = st.session_state.produtos[produto_nome]
    item = ItemComanda(
        produto_nome=produto.nome,
        quantidade=quantidade,
        valor_unitario=produto.valor_unitario
    )
    comanda.adicionar_item(item)
    return "Item adicionado à comanda com sucesso."


def editar_item_comanda(numero_comanda: int, produto_nome: str, nova_quantidade: int) -> str:
    comanda = obter_comanda(numero_comanda)

    if comanda is None:
        return "Comanda não encontrada."

    if comanda.finalizada:
        return "Não é possível editar itens de uma comanda finalizada."

    if nova_quantidade <= 0:
        return "A nova quantidade deve ser maior que zero."

    if comanda.editar_item(produto_nome, nova_quantidade):
        return "Item atualizado com sucesso."

    return "Item não encontrado na comanda."


def remover_item_comanda(numero_comanda: int, produto_nome: str) -> str:
    comanda = obter_comanda(numero_comanda)

    if comanda is None:
        return "Comanda não encontrada."

    if comanda.finalizada:
        return "Não é possível remover itens de uma comanda finalizada."

    if comanda.remover_item(produto_nome):
        return "Item removido com sucesso."

    return "Item não encontrado na comanda."


def finalizar_comanda(numero_comanda: int) -> str:
    comanda = obter_comanda(numero_comanda)

    if comanda is None:
        return "Comanda não encontrada."

    if comanda.finalizada:
        return "A comanda já foi finalizada."

    if not comanda.itens:
        return "Não é possível finalizar uma comanda sem itens."

    comanda.finalizar()
    return "Comanda finalizada com sucesso."


def exibir_mensagem(mensagem: str) -> None:
    if "sucesso" in mensagem.lower():
        st.success(mensagem)
    elif "não é possível" in mensagem.lower() or "não encontrada" in mensagem.lower():
        st.error(mensagem)
    else:
        st.warning(mensagem)


def tela_cadastro_produtos() -> None:
    st.subheader("Cadastro de Produtos")

    with st.form("form_cadastro_produto", clear_on_submit=True):
        nome = st.text_input("Nome do produto")
        valor_unitario = st.number_input(
            "Valor unitário",
            min_value=0.0,
            step=0.01,
            format="%.2f"
        )
        enviar = st.form_submit_button("Cadastrar produto")

        if enviar:
            mensagem = cadastrar_produto(nome, valor_unitario)
            exibir_mensagem(mensagem)

    st.markdown("### Produtos cadastrados")
    if not st.session_state.produtos:
        st.info("Nenhum produto cadastrado até o momento.")
    else:
        for produto in st.session_state.produtos.values():
            st.write(f"- *{produto.nome}* — {formatar_moeda(produto.valor_unitario)}")


def tela_abertura_comandas() -> None:
    st.subheader("Abertura de Comandas")

    with st.form("form_criar_comanda", clear_on_submit=True):
        numero = st.number_input("Número da comanda", min_value=1, step=1)
        enviar = st.form_submit_button("Criar comanda")

        if enviar:
            mensagem = criar_comanda(int(numero))
            exibir_mensagem(mensagem)

    st.markdown("### Comandas registradas")
    if not st.session_state.comandas:
        st.info("Nenhuma comanda criada até o momento.")
    else:
        for comanda in st.session_state.comandas.values():
            status = "Finalizada" if comanda.finalizada else "Aberta"
            st.write(f"- *Comanda {comanda.numero}* — {status}")


def tela_itens_comanda() -> None:
    st.subheader("Lançamento e Gerenciamento de Itens")

    if not st.session_state.comandas:
        st.info("Crie uma comanda antes de registrar itens.")
        return

    if not st.session_state.produtos:
        st.info("Cadastre produtos antes de adicionar itens à comanda.")
        return

    numeros_comanda = sorted(st.session_state.comandas.keys())
    numero_comanda = st.selectbox("Selecione a comanda", numeros_comanda)
    comanda = st.session_state.comandas[numero_comanda]

    col1, col2 = st.columns(2)
    with col1:
        st.write(f"*Número da comanda:* {comanda.numero}")
    with col2:
        st.write(f"*Status:* {'Finalizada' if comanda.finalizada else 'Aberta'}")

    if not comanda.finalizada:
        with st.form("form_adicionar_item", clear_on_submit=True):
            produto_nome = st.selectbox("Produto", list(st.session_state.produtos.keys()))
            quantidade = st.number_input("Quantidade", min_value=1, step=1)
            enviar = st.form_submit_button("Adicionar item")

            if enviar:
                mensagem = adicionar_item_comanda(numero_comanda, produto_nome, int(quantidade))
                exibir_mensagem(mensagem)

    st.markdown("### Itens registrados")

    if not comanda.itens:
        st.info("Nenhum item registrado nesta comanda.")
    else:
        for item in comanda.itens:
            with st.container(border=True):
                col_a, col_b, col_c, col_d = st.columns(4)

                with col_a:
                    st.write(f"*Produto:* {item.produto_nome}")
                with col_b:
                    st.write(f"*Quantidade:* {item.quantidade}")
                with col_c:
                    st.write(f"*Valor unitário:* {formatar_moeda(item.valor_unitario)}")
                with col_d:
                    st.write(f"*Subtotal:* {formatar_moeda(item.calcular_subtotal())}")

                if not comanda.finalizada:
                    col_ed1, col_ed2, col_ed3 = st.columns([2, 1, 1])

                    with col_ed1:
                        nova_quantidade = st.number_input(
                            f"Nova quantidade - {item.produto_nome}",
                            min_value=1,
                            step=1,
                            key=f"qtd_{numero_comanda}_{item.produto_nome}"
                        )

                    with col_ed2:
                        if st.button("Salvar", key=f"salvar_{numero_comanda}_{item.produto_nome}"):
                            mensagem = editar_item_comanda(
                                numero_comanda,
                                item.produto_nome,
                                int(nova_quantidade)
                            )
                            exibir_mensagem(mensagem)
                            st.rerun()

                    with col_ed3:
                        if st.button("Remover", key=f"remover_{numero_comanda}_{item.produto_nome}"):
                            mensagem = remover_item_comanda(numero_comanda, item.produto_nome)
                            exibir_mensagem(mensagem)
                            st.rerun()

    st.markdown("### Total atual da comanda")
    st.metric("Valor total", formatar_moeda(comanda.calcular_total()))


def tela_fechamento() -> None:
    st.subheader("Fechamento da Compra")

    if not st.session_state.comandas:
        st.info("Nenhuma comanda disponível para fechamento.")
        return

    numeros_comanda = sorted(st.session_state.comandas.keys())
    numero_comanda = st.selectbox("Selecione a comanda para fechamento", numeros_comanda, key="select_fechamento")
    comanda = st.session_state.comandas[numero_comanda]

    st.markdown(f"### Resumo da Comanda {comanda.numero}")

    if not comanda.itens:
        st.warning("Esta comanda ainda não possui itens registrados.")
        return

    for item in comanda.itens:
        st.write(
            f"- *{item.produto_nome}* | "
            f"Quantidade: {item.quantidade} | "
            f"Valor unitário: {formatar_moeda(item.valor_unitario)} | "
            f"Subtotal: {formatar_moeda(item.calcular_subtotal())}"
        )

    st.metric("Total da compra", formatar_moeda(comanda.calcular_total()))

    if comanda.finalizada:
        st.success("A comanda já foi finalizada.")
    else:
        if st.button("Finalizar comanda"):
            mensagem = finalizar_comanda(numero_comanda)
            exibir_mensagem(mensagem)
            st.rerun()


def main() -> None:
    st.set_page_config(
        page_title="Padaria Doce Sabor - Comanda Eletrônica",
        page_icon="🥖",
        layout="wide"
    )

    inicializar_estado()

    st.title("Comanda Eletrônica - Padaria Doce Sabor")
    st.write("Sistema de controle de comandas, produtos e fechamento de compras.")

    aba1, aba2, aba3, aba4 = st.tabs([
        "Cadastro de Produtos",
        "Abertura de Comandas",
        "Itens da Comanda",
        "Fechamento"
    ])

    with aba1:
        tela_cadastro_produtos()

    with aba2:
        tela_abertura_comandas()

    with aba3:
        tela_itens_comanda()

    with aba4:
        tela_fechamento()


if __name__ == "__main__":
    main()
