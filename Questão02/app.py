import streamlit as st
from dataclasses import dataclass


@dataclass
class TextoSaida:
    texto: str
    tamanho_letra: int
    cor_fonte: str
    cor_fundo: str
    tipo_componente: str

    def validar(self) -> list[str]:
        erros = []

        if not self.texto or not self.texto.strip():
            erros.append("O texto é obrigatório.")

        if self.tamanho_letra < 8 or self.tamanho_letra > 72:
            erros.append("O tamanho da letra deve estar entre 8 e 72.")

        if self.tipo_componente not in ["label", "edit", "memo"]:
            erros.append("O tipo de componente deve ser label, edit ou memo.")

        return erros

    def estilo_base(self) -> str:
        return f"""
            font-size: {self.tamanho_letra}px;
            color: {self.cor_fonte};
            background-color: {self.cor_fundo};
            border: 1px solid #cfcfcf;
            border-radius: 8px;
            padding: 12px;
            width: 100%;
            box-sizing: border-box;
        """

    def gerar_html(self) -> str:
        estilo = self.estilo_base()
        texto_seguro = self.texto.replace("<", "&lt;").replace(">", "&gt;")

        if self.tipo_componente == "label":
            return f"""
                <div style="{estilo} min-height: 56px; display: flex; align-items: center;">
                    {texto_seguro}
                </div>
            """

        if self.tipo_componente == "edit":
            return f"""
                <div style="{estilo} min-height: 56px; display: flex; align-items: center; white-space: nowrap; overflow: hidden;">
                    {texto_seguro}
                </div>
            """

        return f"""
            <div style="{estilo} min-height: 140px; white-space: pre-wrap;">
                {texto_seguro}
            </div>
        """


def main():
    st.set_page_config(page_title="TextoSaída", page_icon="📝")

    st.title("TextoSaída")

    texto = st.text_area("Texto")
    tamanho = st.slider("Tamanho", 8, 72, 18)
    cor_fonte = st.color_picker("Cor fonte", "#000000")
    cor_fundo = st.color_picker("Cor fundo", "#FFFFFF")
    tipo = st.selectbox("Tipo", ["label", "edit", "memo"])

    ts = TextoSaida(texto, tamanho, cor_fonte, cor_fundo, tipo)

    if st.button("Exibir"):
        erros = ts.validar()
        if erros:
            for e in erros:
                st.error(e)
        else:
            st.markdown(ts.gerar_html(), unsafe_allow_html=True)


if __name__ == "__main__":
    main()
