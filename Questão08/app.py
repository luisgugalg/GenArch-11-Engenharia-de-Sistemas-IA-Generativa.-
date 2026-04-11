import streamlit as st
from dataclasses import dataclass
from typing import List

# =========================
# Modelo
# =========================
@dataclass
class CD:
    artista: str
    titulo: str
    ano: int

    def atualizar(self, artista: str, titulo: str, ano: int) -> None:
        self.artista = artista
        self.titulo = titulo
        self.ano = ano


class ColecaoCDs:
    def __init__(self) -> None:
        self.cds: List[CD] = []

    def adicionar_cd(self, cd: CD) -> None:
        self.cds.append(cd)

    def listar_cds(self) -> List[CD]:
        return self.cds

    def pesquisar(self, termo: str) -> List[tuple[int, CD]]:
        termo = termo.strip().lower()
        if not termo:
            return list(enumerate(self.cds))

        resultado = []
        for i, cd in enumerate(self.cds):
            if termo in cd.titulo.lower() or termo in cd.artista.lower():
                resultado.append((i, cd))
        return resultado

    def editar_cd(self, indice: int, artista: str, titulo: str, ano: int) -> None:
        if 0 <= indice < len(self.cds):
            self.cds[indice].atualizar(artista, titulo, ano)

    def excluir_cd(self, indice: int) -> None:
        if 0 <= indice < len(self.cds):
            del self.cds[indice]

    def ordenar_por(self, criterio: str) -> List[tuple[int, CD]]:
        cds_com_indice = list(enumerate(self.cds))

        if criterio == "Título":
            return sorted(cds_com_indice, key=lambda item: item[1].titulo.lower())
        if criterio == "Artista":
            return sorted(cds_com_indice, key=lambda item: item[1].artista.lower())
        if criterio == "Ano":
            return sorted(cds_com_indice, key=lambda item: item[1].ano)

        return cds_com_indice


# =========================
# Estado da aplicação
# =========================
if "colecao" not in st.session_state:
    st.session_state.colecao = ColecaoCDs()

if "modo_edicao" not in st.session_state:
    st.session_state.modo_edicao = False

if "indice_edicao" not in st.session_state:
    st.session_state.indice_edicao = None


colecao: ColecaoCDs = st.session_state.colecao


# =========================
# Interface
# =========================
st.set_page_config(page_title="Coleção de CDs", page_icon="💿", layout="wide")

st.title("💿 Coleção de CDs")
st.markdown("Sistema simples para cadastro, consulta, edição e exclusão de CDs.")

st.divider()

col_form, col_lista = st.columns([1, 2], gap="large")

with col_form:
    st.subheader("Cadastro de CD")

    if st.session_state.modo_edicao and st.session_state.indice_edicao is not None:
        cd_editando = colecao.cds[st.session_state.indice_edicao]
        artista_padrao = cd_editando.artista
        titulo_padrao = cd_editando.titulo
        ano_padrao = cd_editando.ano
        titulo_formulario = "Editar CD"
        botao_texto = "Salvar alterações"
    else:
        artista_padrao = ""
        titulo_padrao = ""
        ano_padrao = 2000
        titulo_formulario = "Novo CD"
        botao_texto = "Cadastrar CD"

    with st.form("form_cd", clear_on_submit=not st.session_state.modo_edicao):
        st.markdown(f"*{titulo_formulario}*")

        artista = st.text_input("Cantor(a) ou conjunto", value=artista_padrao)
        titulo = st.text_input("Título do CD", value=titulo_padrao)
        ano = st.number_input(
            "Ano de lançamento",
            min_value=1900,
            max_value=2100,
            value=int(ano_padrao),
            step=1
        )

        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            enviado = st.form_submit_button(botao_texto, use_container_width=True)
        with col_btn2:
            cancelar = st.form_submit_button("Cancelar edição", use_container_width=True)

        if enviado:
            if not artista.strip() or not titulo.strip():
                st.warning("Preencha o nome do artista/conjunto e o título do CD.")
            else:
                if st.session_state.modo_edicao and st.session_state.indice_edicao is not None:
                    colecao.editar_cd(
                        st.session_state.indice_edicao,
                        artista.strip(),
                        titulo.strip(),
                        int(ano)
                    )
                    st.session_state.modo_edicao = False
                    st.session_state.indice_edicao = None
                    st.success("CD atualizado com sucesso.")
                    st.rerun()
                else:
                    novo_cd = CD(
                        artista=artista.strip(),
                        titulo=titulo.strip(),
                        ano=int(ano)
                    )
                    colecao.adicionar_cd(novo_cd)
                    st.success("CD cadastrado com sucesso.")
                    st.rerun()

        if cancelar:
            st.session_state.modo_edicao = False
            st.session_state.indice_edicao = None
            st.rerun()

with col_lista:
    st.subheader("Consulta e listagem")

    col_busca, col_ordem = st.columns([2, 1])

    with col_busca:
        termo_busca = st.text_input(
            "Buscar por título ou artista",
            placeholder="Digite parte do título ou do artista..."
        )

    with col_ordem:
        criterio_ordenacao = st.selectbox(
            "Ordenar por",
            ["Título", "Artista", "Ano"]
        )

    resultados_busca = colecao.pesquisar(termo_busca)

    if criterio_ordenacao == "Título":
        resultados = sorted(resultados_busca, key=lambda item: item[1].titulo.lower())
    elif criterio_ordenacao == "Artista":
        resultados = sorted(resultados_busca, key=lambda item: item[1].artista.lower())
    else:
        resultados = sorted(resultados_busca, key=lambda item: item[1].ano)

    st.markdown(f"*Total de CDs encontrados:* {len(resultados)}")

    if resultados:
        for indice_original, cd in resultados:
            with st.container(border=True):
                col_info, col_acoes = st.columns([4, 1])

                with col_info:
                    st.markdown(f"### {cd.titulo}")
                    st.write(f"*Artista/Conjunto:* {cd.artista}")
                    st.write(f"*Ano de lançamento:* {cd.ano}")

                with col_acoes:
                    if st.button("Editar", key=f"editar_{indice_original}", use_container_width=True):
                        st.session_state.modo_edicao = True
                        st.session_state.indice_edicao = indice_original
                        st.rerun()

                    if st.button("Excluir", key=f"excluir_{indice_original}", use_container_width=True):
                        colecao.excluir_cd(indice_original)
                        st.success("CD excluído com sucesso.")
                        st.rerun()
    else:
        st.info("Nenhum CD encontrado.")

st.divider()
st.caption("Aplicação desenvolvida em Python com Streamlit.")
