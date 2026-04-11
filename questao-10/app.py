Questão 10 - Diagrama de Classes 


Questão 10 - Streamilit


import streamlit as st
from dataclasses import dataclass
from datetime import date, time
from typing import List, Optional


# =========================
# MODELOS
# =========================
@dataclass
class Funcionario:
    id: int
    nome: str
    cargo: str
    ramal: str


@dataclass
class Sala:
    id: int
    numero: str
    quantidade_lugares: int


@dataclass
class Reuniao:
    id: int
    assunto: str
    data: date
    horario_inicio: time
    horario_fim: time
    funcionario_id: int
    sala_id: int

    def conflito_com(self, outra: "Reuniao") -> bool:
        if self.data != outra.data:
            return False
        if self.sala_id != outra.sala_id:
            return False

        inicio_1 = self.horario_inicio
        fim_1 = self.horario_fim
        inicio_2 = outra.horario_inicio
        fim_2 = outra.horario_fim

        return inicio_1 < fim_2 and inicio_2 < fim_1


# =========================
# SISTEMA
# =========================
class SistemaReservas:
    def _init_(self):
        self.funcionarios: List[Funcionario] = []
        self.salas: List[Sala] = []
        self.reunioes: List[Reuniao] = []

        self._contador_funcionarios = 1
        self._contador_salas = 1
        self._contador_reunioes = 1

    # -------- Funcionários --------
    def cadastrar_funcionario(self, nome: str, cargo: str, ramal: str) -> Funcionario:
        funcionario = Funcionario(
            id=self._contador_funcionarios,
            nome=nome,
            cargo=cargo,
            ramal=ramal
        )
        self.funcionarios.append(funcionario)
        self._contador_funcionarios += 1
        return funcionario

    def buscar_funcionario_por_id(self, funcionario_id: int) -> Optional[Funcionario]:
        for funcionario in self.funcionarios:
            if funcionario.id == funcionario_id:
                return funcionario
        return None

    # -------- Salas --------
    def cadastrar_sala(self, numero: str, quantidade_lugares: int) -> Sala:
        if any(sala.numero == numero for sala in self.salas):
            raise ValueError("Já existe uma sala com este número.")

        sala = Sala(
            id=self._contador_salas,
            numero=numero,
            quantidade_lugares=quantidade_lugares
        )
        self.salas.append(sala)
        self._contador_salas += 1
        return sala

    def buscar_sala_por_id(self, sala_id: int) -> Optional[Sala]:
        for sala in self.salas:
            if sala.id == sala_id:
                return sala
        return None

    # -------- Reuniões --------
    def buscar_reuniao_por_id(self, reuniao_id: int) -> Optional[Reuniao]:
        for reuniao in self.reunioes:
            if reuniao.id == reuniao_id:
                return reuniao
        return None

    def verificar_conflito(
        self,
        data_reuniao: date,
        horario_inicio: time,
        horario_fim: time,
        sala_id: int,
        ignorar_reuniao_id: int = 0
    ) -> bool:
        reuniao_teste = Reuniao(
            id=-1,
            assunto="teste",
            data=data_reuniao,
            horario_inicio=horario_inicio,
            horario_fim=horario_fim,
            funcionario_id=-1,
            sala_id=sala_id
        )

        for reuniao in self.reunioes:
            if ignorar_reuniao_id and reuniao.id == ignorar_reuniao_id:
                continue
            if reuniao_teste.conflito_com(reuniao):
                return True

        return False

    def agendar_reuniao(
        self,
        assunto: str,
        data_reuniao: date,
        horario_inicio: time,
        horario_fim: time,
        funcionario_id: int,
        sala_id: int
    ) -> Reuniao:
        if horario_inicio >= horario_fim:
            raise ValueError("O horário de início deve ser menor que o horário de fim.")

        if self.buscar_funcionario_por_id(funcionario_id) is None:
            raise ValueError("Funcionário não encontrado.")

        if self.buscar_sala_por_id(sala_id) is None:
            raise ValueError("Sala não encontrada.")

        if self.verificar_conflito(data_reuniao, horario_inicio, horario_fim, sala_id):
            raise ValueError("Conflito de horário: a sala já está ocupada nesse período.")

        reuniao = Reuniao(
            id=self._contador_reunioes,
            assunto=assunto,
            data=data_reuniao,
            horario_inicio=horario_inicio,
            horario_fim=horario_fim,
            funcionario_id=funcionario_id,
            sala_id=sala_id
        )
        self.reunioes.append(reuniao)
        self._contador_reunioes += 1
        return reuniao

    def editar_reuniao(
        self,
        reuniao_id: int,
        assunto: str,
        data_reuniao: date,
        horario_inicio: time,
        horario_fim: time,
        funcionario_id: int,
        sala_id: int
    ) -> bool:
        reuniao = self.buscar_reuniao_por_id(reuniao_id)
        if reuniao is None:
            raise ValueError("Reunião não encontrada.")

        if horario_inicio >= horario_fim:
            raise ValueError("O horário de início deve ser menor que o horário de fim.")

        if self.verificar_conflito(
            data_reuniao,
            horario_inicio,
            horario_fim,
            sala_id,
            ignorar_reuniao_id=reuniao_id
        ):
            raise ValueError("Conflito de horário: a sala já está ocupada nesse período.")

        reuniao.assunto = assunto
        reuniao.data = data_reuniao
        reuniao.horario_inicio = horario_inicio
        reuniao.horario_fim = horario_fim
        reuniao.funcionario_id = funcionario_id
        reuniao.sala_id = sala_id
        return True

    def realocar_reuniao(
        self,
        reuniao_id: int,
        nova_data: date,
        novo_inicio: time,
        novo_fim: time,
        nova_sala_id: int
    ) -> bool:
        reuniao = self.buscar_reuniao_por_id(reuniao_id)
        if reuniao is None:
            raise ValueError("Reunião não encontrada.")

        if novo_inicio >= novo_fim:
            raise ValueError("O horário de início deve ser menor que o horário de fim.")

        if self.verificar_conflito(
            nova_data,
            novo_inicio,
            novo_fim,
            nova_sala_id,
            ignorar_reuniao_id=reuniao_id
        ):
            raise ValueError("Não foi possível realocar: conflito de horário na sala escolhida.")

        reuniao.data = nova_data
        reuniao.horario_inicio = novo_inicio
        reuniao.horario_fim = novo_fim
        reuniao.sala_id = nova_sala_id
        return True

    def excluir_reuniao(self, reuniao_id: int) -> bool:
        reuniao = self.buscar_reuniao_por_id(reuniao_id)
        if reuniao is None:
            return False
        self.reunioes.remove(reuniao)
        return True

    def consultar_salas_livres(
        self,
        data_reuniao: date,
        horario_inicio: time,
        horario_fim: time
    ) -> List[Sala]:
        salas_livres = []
        for sala in self.salas:
            if not self.verificar_conflito(data_reuniao, horario_inicio, horario_fim, sala.id):
                salas_livres.append(sala)
        return salas_livres

    def listar_reunioes(self) -> List[Reuniao]:
        return sorted(
            self.reunioes,
            key=lambda r: (r.data, r.horario_inicio, r.horario_fim)
        )


# =========================
# FUNÇÕES AUXILIARES
# =========================
def inicializar_sistema():
    if "sistema" not in st.session_state:
        sistema = SistemaReservas()

        # Dados iniciais opcionais
        sistema.cadastrar_funcionario("Patrícia", "Gerente Administrativa", "101")
        sistema.cadastrar_funcionario("Carlos", "Analista", "102")

        sistema.cadastrar_sala("Sala 1", 6)
        sistema.cadastrar_sala("Sala 2", 10)
        sistema.cadastrar_sala("Sala 3", 20)

        st.session_state.sistema = sistema


def formatar_funcionario(funcionario: Funcionario) -> str:
    return f"{funcionario.id} - {funcionario.nome} | {funcionario.cargo} | Ramal: {funcionario.ramal}"


def formatar_sala(sala: Sala) -> str:
    return f"{sala.id} - {sala.numero} | {sala.quantidade_lugares} lugares"


def obter_mapa_funcionarios(sistema: SistemaReservas):
    return {formatar_funcionario(f): f.id for f in sistema.funcionarios}


def obter_mapa_salas(sistema: SistemaReservas):
    return {formatar_sala(s): s.id for s in sistema.salas}


def obter_descricao_reuniao(sistema: SistemaReservas, reuniao: Reuniao) -> str:
    funcionario = sistema.buscar_funcionario_por_id(reuniao.funcionario_id)
    sala = sistema.buscar_sala_por_id(reuniao.sala_id)

    nome_funcionario = funcionario.nome if funcionario else "Desconhecido"
    numero_sala = sala.numero if sala else "Desconhecida"

    return (
        f"ID {reuniao.id} | {reuniao.assunto} | "
        f"{reuniao.data.strftime('%d/%m/%Y')} | "
        f"{reuniao.horario_inicio.strftime('%H:%M')} às {reuniao.horario_fim.strftime('%H:%M')} | "
        f"Sala: {numero_sala} | Responsável: {nome_funcionario}"
    )


def exibir_reunioes(sistema: SistemaReservas):
    reunioes = sistema.listar_reunioes()
    if not reunioes:
        st.info("Nenhuma reunião agendada.")
        return

    for reuniao in reunioes:
        funcionario = sistema.buscar_funcionario_por_id(reuniao.funcionario_id)
        sala = sistema.buscar_sala_por_id(reuniao.sala_id)

        with st.container(border=True):
            st.markdown(f"*ID:* {reuniao.id}")
            st.markdown(f"*Assunto:* {reuniao.assunto}")
            st.markdown(f"*Data:* {reuniao.data.strftime('%d/%m/%Y')}")
            st.markdown(
                f"*Horário:* {reuniao.horario_inicio.strftime('%H:%M')} às {reuniao.horario_fim.strftime('%H:%M')}"
            )
            st.markdown(f"*Responsável:* {funcionario.nome if funcionario else 'Não encontrado'}")
            st.markdown(f"*Sala:* {sala.numero if sala else 'Não encontrada'}")


# =========================
# INTERFACE STREAMLIT
# =========================
def main():
    st.set_page_config(page_title="Controle de Salas de Reunião", layout="wide")
    inicializar_sistema()

    sistema: SistemaReservas = st.session_state.sistema

    st.title("Sistema de Controle de Salas de Reunião")
    st.write("Aplicação para cadastro de funcionários, salas, agendamento, realocação e consulta de disponibilidade.")

    abas = st.tabs([
        "Funcionários",
        "Salas",
        "Agendamentos",
        "Editar / Excluir",
        "Realocação",
        "Consulta de Salas Livres",
        "Reuniões Agendadas"
    ])

    # =========================
    # ABA 1 - FUNCIONÁRIOS
    # =========================
    with abas[0]:
        st.subheader("Cadastro de Funcionários")

        with st.form("form_funcionario"):
            nome = st.text_input("Nome")
            cargo = st.text_input("Cargo")
            ramal = st.text_input("Ramal")
            enviar = st.form_submit_button("Cadastrar funcionário")

            if enviar:
                if not nome.strip() or not cargo.strip() or not ramal.strip():
                    st.error("Preencha todos os campos.")
                else:
                    sistema.cadastrar_funcionario(nome.strip(), cargo.strip(), ramal.strip())
                    st.success("Funcionário cadastrado com sucesso.")

        st.markdown("### Funcionários cadastrados")
        if sistema.funcionarios:
            for funcionario in sistema.funcionarios:
                with st.container(border=True):
                    st.write(f"*ID:* {funcionario.id}")
                    st.write(f"*Nome:* {funcionario.nome}")
                    st.write(f"*Cargo:* {funcionario.cargo}")
                    st.write(f"*Ramal:* {funcionario.ramal}")
        else:
            st.info("Nenhum funcionário cadastrado.")

    # =========================
    # ABA 2 - SALAS
    # =========================
    with abas[1]:
        st.subheader("Cadastro de Salas")

        with st.form("form_sala"):
            numero = st.text_input("Número / Nome da sala")
            quantidade_lugares = st.number_input("Quantidade de lugares", min_value=1, step=1)
            enviar = st.form_submit_button("Cadastrar sala")

            if enviar:
                try:
                    if not numero.strip():
                        st.error("Informe o número ou nome da sala.")
                    else:
                        sistema.cadastrar_sala(numero.strip(), int(quantidade_lugares))
                        st.success("Sala cadastrada com sucesso.")
                except ValueError as e:
                    st.error(str(e))

        st.markdown("### Salas cadastradas")
        if sistema.salas:
            for sala in sistema.salas:
                with st.container(border=True):
                    st.write(f"*ID:* {sala.id}")
                    st.write(f"*Sala:* {sala.numero}")
                    st.write(f"*Lugares:* {sala.quantidade_lugares}")
        else:
            st.info("Nenhuma sala cadastrada.")

    # =========================
    # ABA 3 - AGENDAMENTOS
    # =========================
    with abas[2]:
        st.subheader("Agendar Reunião")

        if not sistema.funcionarios:
            st.warning("Cadastre pelo menos um funcionário antes de agendar reuniões.")
        elif not sistema.salas:
            st.warning("Cadastre pelo menos uma sala antes de agendar reuniões.")
        else:
            mapa_funcionarios = obter_mapa_funcionarios(sistema)
            mapa_salas = obter_mapa_salas(sistema)

            with st.form("form_agendamento"):
                assunto = st.text_input("Assunto da reunião")
                data_reuniao = st.date_input("Data", value=date.today())
                col1, col2 = st.columns(2)
                with col1:
                    horario_inicio = st.time_input("Horário de início", value=time(9, 0))
                with col2:
                    horario_fim = st.time_input("Horário de fim", value=time(10, 0))

                funcionario_selecionado = st.selectbox(
                    "Funcionário responsável",
                    options=list(mapa_funcionarios.keys())
                )

                sala_selecionada = st.selectbox(
                    "Sala",
                    options=list(mapa_salas.keys())
                )

                enviar = st.form_submit_button("Agendar reunião")

                if enviar:
                    try:
                        if not assunto.strip():
                            st.error("Informe o assunto da reunião.")
                        else:
                            sistema.agendar_reuniao(
                                assunto=assunto.strip(),
                                data_reuniao=data_reuniao,
                                horario_inicio=horario_inicio,
                                horario_fim=horario_fim,
                                funcionario_id=mapa_funcionarios[funcionario_selecionado],
                                sala_id=mapa_salas[sala_selecionada]
                            )
                            st.success("Reunião agendada com sucesso.")
                    except ValueError as e:
                        st.error(str(e))

    # =========================
    # ABA 4 - EDITAR / EXCLUIR
    # =========================
    with abas[3]:
        st.subheader("Editar ou Excluir Reunião")

        reunioes = sistema.listar_reunioes()
        if not reunioes:
            st.info("Não há reuniões para editar ou excluir.")
        else:
            mapa_reunioes = {obter_descricao_reuniao(sistema, r): r.id for r in reunioes}
            reuniao_escolhida = st.selectbox("Selecione a reunião", options=list(mapa_reunioes.keys()))
            reuniao_id = mapa_reunioes[reuniao_escolhida]
            reuniao = sistema.buscar_reuniao_por_id(reuniao_id)

            mapa_funcionarios = obter_mapa_funcionarios(sistema)
            mapa_salas = obter_mapa_salas(sistema)

            funcionario_atual = sistema.buscar_funcionario_por_id(reuniao.funcionario_id)
            sala_atual = sistema.buscar_sala_por_id(reuniao.sala_id)

            lista_funcionarios = list(mapa_funcionarios.keys())
            lista_salas = list(mapa_salas.keys())

            indice_funcionario = 0
            indice_sala = 0

            for i, texto in enumerate(lista_funcionarios):
                if mapa_funcionarios[texto] == reuniao.funcionario_id:
                    indice_funcionario = i
                    break

            for i, texto in enumerate(lista_salas):
                if mapa_salas[texto] == reuniao.sala_id:
                    indice_sala = i
                    break

            with st.form("form_editar_reuniao"):
                novo_assunto = st.text_input("Assunto", value=reuniao.assunto)
                nova_data = st.date_input("Data", value=reuniao.data, key="editar_data")
                col1, col2 = st.columns(2)
                with col1:
                    novo_inicio = st.time_input("Horário de início", value=reuniao.horario_inicio, key="editar_inicio")
                with col2:
                    novo_fim = st.time_input("Horário de fim", value=reuniao.horario_fim, key="editar_fim")

                novo_funcionario = st.selectbox(
                    "Funcionário responsável",
                    options=lista_funcionarios,
                    index=indice_funcionario
                )
                nova_sala = st.selectbox(
                    "Sala",
                    options=lista_salas,
                    index=indice_sala
                )

                col_editar, col_excluir = st.columns(2)
                editar = col_editar.form_submit_button("Salvar alterações")
                excluir = col_excluir.form_submit_button("Excluir reunião")

                if editar:
                    try:
                        sistema.editar_reuniao(
                            reuniao_id=reuniao.id,
                            assunto=novo_assunto.strip(),
                            data_reuniao=nova_data,
                            horario_inicio=novo_inicio,
                            horario_fim=novo_fim,
                            funcionario_id=mapa_funcionarios[novo_funcionario],
                            sala_id=mapa_salas[nova_sala]
                        )
                        st.success("Reunião editada com sucesso.")
                    except ValueError as e:
                        st.error(str(e))

                if excluir:
                    if sistema.excluir_reuniao(reuniao.id):
                        st.success("Reunião excluída com sucesso.")
                    else:
                        st.error("Não foi possível excluir a reunião.")

    # =========================
    # ABA 5 - REALOCAÇÃO
    # =========================
    with abas[4]:
        st.subheader("Realocação de Reunião")

        reunioes = sistema.listar_reunioes()
        if not reunioes:
            st.info("Não há reuniões para realocar.")
        else:
            mapa_reunioes = {obter_descricao_reuniao(sistema, r): r.id for r in reunioes}
            mapa_salas = obter_mapa_salas(sistema)

            reuniao_escolhida = st.selectbox("Selecione a reunião para realocar", options=list(mapa_reunioes.keys()))
            reuniao_id = mapa_reunioes[reuniao_escolhida]
            reuniao = sistema.buscar_reuniao_por_id(reuniao_id)

            lista_salas = list(mapa_salas.keys())
            indice_sala = 0
            for i, texto in enumerate(lista_salas):
                if mapa_salas[texto] == reuniao.sala_id:
                    indice_sala = i
                    break

            with st.form("form_realocar"):
                nova_data = st.date_input("Nova data", value=reuniao.data, key="realocar_data")
                col1, col2 = st.columns(2)
                with col1:
                    novo_inicio = st.time_input("Novo horário de início", value=reuniao.horario_inicio, key="realocar_inicio")
                with col2:
                    novo_fim = st.time_input("Novo horário de fim", value=reuniao.horario_fim, key="realocar_fim")

                nova_sala = st.selectbox("Nova sala", options=lista_salas, index=indice_sala)
                realocar = st.form_submit_button("Realocar reunião")

                if realocar:
                    try:
                        sistema.realocar_reuniao(
                            reuniao_id=reuniao.id,
                            nova_data=nova_data,
                            novo_inicio=novo_inicio,
                            novo_fim=novo_fim,
                            nova_sala_id=mapa_salas[nova_sala]
                        )
                        st.success("Reunião realocada com sucesso.")
                    except ValueError as e:
                        st.error(str(e))

    # =========================
    # ABA 6 - CONSULTA DE SALAS LIVRES
    # =========================
    with abas[5]:
        st.subheader("Consulta de Salas Livres")

        if not sistema.salas:
            st.info("Nenhuma sala cadastrada.")
        else:
            with st.form("form_consulta"):
                data_consulta = st.date_input("Data da consulta", value=date.today(), key="consulta_data")
                col1, col2 = st.columns(2)
                with col1:
                    inicio_consulta = st.time_input("Horário inicial", value=time(8, 0), key="consulta_inicio")
                with col2:
                    fim_consulta = st.time_input("Horário final", value=time(9, 0), key="consulta_fim")

                consultar = st.form_submit_button("Consultar salas livres")

                if consultar:
                    if inicio_consulta >= fim_consulta:
                        st.error("O horário inicial deve ser menor que o horário final.")
                    else:
                        salas_livres = sistema.consultar_salas_livres(
                            data_reuniao=data_consulta,
                            horario_inicio=inicio_consulta,
                            horario_fim=fim_consulta
                        )

                        st.markdown("### Resultado da consulta")
                        st.write(
                            f"Período pesquisado: *{data_consulta.strftime('%d/%m/%Y')}* "
                            f"das *{inicio_consulta.strftime('%H:%M')}* às *{fim_consulta.strftime('%H:%M')}*"
                        )

                        if salas_livres:
                            for sala in salas_livres:
                                with st.container(border=True):
                                    st.write(f"*Sala:* {sala.numero}")
                                    st.write(f"*Capacidade:* {sala.quantidade_lugares} lugares")
                        else:
                            st.warning("Não há salas livres para esse período.")

    # =========================
    # ABA 7 - LISTAGEM DE REUNIÕES
    # =========================
    with abas[6]:
        st.subheader("Reuniões Agendadas")
        exibir_reunioes(sistema)


if _name_ == "_main_":
    main()



