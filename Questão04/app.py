import json
from dataclasses import dataclass, asdict
from datetime import date, datetime, timedelta, time
from pathlib import Path
from typing import List

import streamlit as st


# =========================
# Configuração da aplicação
# =========================
st.set_page_config(
    page_title="Controle de Horários de Remédios",
    page_icon="💊",
    layout="wide",
)

DATA_FILE = Path("dados_remedios.json")


# =========================
# Modelos
# =========================
@dataclass
class Remedio:
    id: int
    paciente: str
    nome_remedio: str
    dosagem: str
    data_inicio: str
    quantidade_dias: int
    vezes_ao_dia: int
    horarios: List[str]

    def data_inicio_obj(self) -> date:
        return datetime.strptime(self.data_inicio, "%Y-%m-%d").date()

    def data_final_obj(self) -> date:
        return self.data_inicio_obj() + timedelta(days=self.quantidade_dias - 1)

    def data_final_str(self) -> str:
        return self.data_final_obj().strftime("%d/%m/%Y")

    def esta_ativo_no_dia(self, dia: date) -> bool:
        return self.data_inicio_obj() <= dia <= self.data_final_obj()


# =========================
# Persistência
# =========================
def carregar_dados() -> List[Remedio]:
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            dados = json.load(f)
        return [Remedio(**item) for item in dados]
    except (json.JSONDecodeError, TypeError):
        return []


def salvar_dados(remedios: List[Remedio]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([asdict(r) for r in remedios], f, ensure_ascii=False, indent=2)


def proximo_id(remedios: List[Remedio]) -> int:
    if not remedios:
        return 1
    return max(r.id for r in remedios) + 1


# =========================
# Utilidades de horário
# =========================
def minutos_para_hora_str(minutos: int) -> str:
    horas = (minutos // 60) % 24
    mins = minutos % 60
    return f"{horas:02d}:{mins:02d}"


def hora_str_para_minutos(hora_str: str) -> int:
    h, m = map(int, hora_str.split(":"))
    return h * 60 + m


def formatar_data_br(d: date) -> str:
    return d.strftime("%d/%m/%Y")


def sugerir_horarios(vezes_ao_dia: int) -> List[str]:
    """
    Gera sugestões de horários distribuídas ao longo do dia.
    A lógica considera uma janela preferencial entre 06:00 e 22:00.
    """
    if vezes_ao_dia <= 0:
        return []

    base_map = {
        1: [8 * 60],
        2: [8 * 60, 20 * 60],
        3: [6 * 60, 14 * 60, 22 * 60],
        4: [6 * 60, 12 * 60, 18 * 60, 22 * 60],
        5: [6 * 60, 10 * 60, 14 * 60, 18 * 60, 22 * 60],
        6: [6 * 60, 9 * 60, 12 * 60, 15 * 60, 18 * 60, 21 * 60],
    }

    if vezes_ao_dia in base_map:
        return [minutos_para_hora_str(m) for m in base_map[vezes_ao_dia]]

    inicio_janela = 6 * 60
    fim_janela = 22 * 60
    intervalo = (fim_janela - inicio_janela) / max(vezes_ao_dia - 1, 1)

    sugestoes = []
    for i in range(vezes_ao_dia):
        minuto = round(inicio_janela + i * intervalo)
        sugestoes.append(minutos_para_hora_str(minuto))

    return sugestoes


def ordenar_horarios(horarios: List[str]) -> List[str]:
    return sorted(horarios, key=hora_str_para_minutos)


def reorganizar_horarios_do_dia(
    horarios: List[str],
    horario_atual: str,
    intervalo_minimo_min: int = 60
) -> List[str]:
    """
    Reorganiza os horários restantes do dia a partir do momento atual.
    Mantém a quantidade de doses, distribuindo o restante do dia até 22:00.
    """
    if not horarios:
        return []

    horarios_ordenados = ordenar_horarios(horarios)
    atual_min = hora_str_para_minutos(horario_atual)
    fim_do_dia = 22 * 60

    atrasados = [h for h in horarios_ordenados if hora_str_para_minutos(h) < atual_min]
    pendentes = [h for h in horarios_ordenados if hora_str_para_minutos(h) >= atual_min]

    total_restante = len(atrasados) + len(pendentes)
    if total_restante <= 0:
        return horarios_ordenados

    if total_restante == 1:
        novo_primeiro = min(atual_min + 5, fim_do_dia)
        return [minutos_para_hora_str(novo_primeiro)]

    espaco_disponivel = fim_do_dia - atual_min
    intervalo = max(intervalo_minimo_min, espaco_disponivel // max(total_restante - 1, 1))

    novos = []
    for i in range(total_restante):
        minuto = atual_min + i * intervalo
        if minuto > fim_do_dia:
            minuto = fim_do_dia
        novos.append(minutos_para_hora_str(minuto))

    return ordenar_horarios(list(dict.fromkeys(novos)))


def gerar_planilha_do_dia(remedios: List[Remedio], dia: date) -> List[dict]:
    planilha = []

    for remedio in remedios:
        if remedio.esta_ativo_no_dia(dia):
            for horario in ordenar_horarios(remedio.horarios):
                planilha.append(
                    {
                        "Horário": horario,
                        "Paciente": remedio.paciente,
                        "Remédio": remedio.nome_remedio,
                        "Dosagem": remedio.dosagem,
                        "Início": formatar_data_br(remedio.data_inicio_obj()),
                        "Fim": remedio.data_final_str(),
                    }
                )

    planilha.sort(key=lambda item: hora_str_para_minutos(item["Horário"]))
    return planilha


# =========================
# Estado da sessão
# =========================
if "remedios" not in st.session_state:
    st.session_state.remedios = carregar_dados()

if "modo_edicao" not in st.session_state:
    st.session_state.modo_edicao = False

if "id_edicao" not in st.session_state:
    st.session_state.id_edicao = None


# =========================
# Interface
# =========================
st.title("💊 Controle de Horários de Remédios")
st.caption("Cadastro, sugestão de horários, planilha diária e reorganização em caso de atraso.")


def buscar_remedio_por_id(remedios: List[Remedio], remedio_id: int):
    for r in remedios:
        if r.id == remedio_id:
            return r
    return None


def remover_remedio(remedio_id: int):
    st.session_state.remedios = [r for r in st.session_state.remedios if r.id != remedio_id]
    salvar_dados(st.session_state.remedios)


col_esq, col_dir = st.columns([1.1, 1.4])

# =========================
# Área de cadastro / edição
# =========================
with col_esq:
    st.subheader("Cadastro e edição")

    remedio_em_edicao = None
    if st.session_state.modo_edicao and st.session_state.id_edicao is not None:
        remedio_em_edicao = buscar_remedio_por_id(
            st.session_state.remedios, st.session_state.id_edicao
        )

    with st.container(border=True):
        if remedio_em_edicao:
            st.info(f"Editando registro #{remedio_em_edicao.id} - {remedio_em_edicao.nome_remedio}")
        else:
            st.write("Preencha os dados do tratamento.")

        paciente_default = remedio_em_edicao.paciente if remedio_em_edicao else ""
        nome_default = remedio_em_edicao.nome_remedio if remedio_em_edicao else ""
        dosagem_default = remedio_em_edicao.dosagem if remedio_em_edicao else ""
        data_default = (
            remedio_em_edicao.data_inicio_obj() if remedio_em_edicao else date.today()
        )
        dias_default = remedio_em_edicao.quantidade_dias if remedio_em_edicao else 7
        vezes_default = remedio_em_edicao.vezes_ao_dia if remedio_em_edicao else 3

        paciente = st.text_input("Nome de quem vai tomar o remédio", value=paciente_default)
        nome_remedio = st.text_input("Nome do remédio", value=nome_default)

        col1, col2 = st.columns(2)
        with col1:
            dosagem = st.text_input("Dosagem", value=dosagem_default, placeholder="Ex.: 500 mg")
            data_inicio = st.date_input("Data de início", value=data_default, format="DD/MM/YYYY")
        with col2:
            quantidade_dias = st.number_input(
                "Quantidade de dias",
                min_value=1,
                step=1,
                value=dias_default,
            )
            vezes_ao_dia = st.number_input(
                "Quantidade de vezes ao dia",
                min_value=1,
                max_value=12,
                step=1,
                value=vezes_default,
            )

        sugestoes = sugerir_horarios(int(vezes_ao_dia))
        horarios_default = remedio_em_edicao.horarios if remedio_em_edicao else sugestoes

        horarios_escolhidos = st.multiselect(
            "Escolha os melhores horários",
            options=sugestoes,
            default=horarios_default if set(horarios_default).issubset(set(sugestoes)) else sugestoes,
            help="As sugestões são geradas automaticamente com base na quantidade de vezes ao dia.",
        )

        if len(horarios_escolhidos) != int(vezes_ao_dia):
            st.warning(
                f"Selecione exatamente {int(vezes_ao_dia)} horário(s) para manter a prescrição correta."
            )

        data_final_prevista = data_inicio + timedelta(days=int(quantidade_dias) - 1)
        st.success(f"Data final do tratamento: {formatar_data_br(data_final_prevista)}")

        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            salvar_click = st.button(
                "Salvar registro" if not remedio_em_edicao else "Atualizar registro",
                use_container_width=True,
            )
        with col_btn2:
            cancelar_click = st.button("Cancelar edição", use_container_width=True)

        if cancelar_click:
            st.session_state.modo_edicao = False
            st.session_state.id_edicao = None
            st.rerun()

        if salvar_click:
            erros = []

            if not paciente.strip():
                erros.append("Informe o nome do paciente.")
            if not nome_remedio.strip():
                erros.append("Informe o nome do remédio.")
            if not dosagem.strip():
                erros.append("Informe a dosagem.")
            if len(horarios_escolhidos) != int(vezes_ao_dia):
                erros.append("Selecione a quantidade correta de horários.")

            if erros:
                for erro in erros:
                    st.error(erro)
            else:
                horarios_finais = ordenar_horarios(horarios_escolhidos)

                if remedio_em_edicao:
                    remedio_em_edicao.paciente = paciente.strip()
                    remedio_em_edicao.nome_remedio = nome_remedio.strip()
                    remedio_em_edicao.dosagem = dosagem.strip()
                    remedio_em_edicao.data_inicio = data_inicio.isoformat()
                    remedio_em_edicao.quantidade_dias = int(quantidade_dias)
                    remedio_em_edicao.vezes_ao_dia = int(vezes_ao_dia)
                    remedio_em_edicao.horarios = horarios_finais
                    st.success("Registro atualizado com sucesso.")
                else:
                    novo = Remedio(
                        id=proximo_id(st.session_state.remedios),
                        paciente=paciente.strip(),
                        nome_remedio=nome_remedio.strip(),
                        dosagem=dosagem.strip(),
                        data_inicio=data_inicio.isoformat(),
                        quantidade_dias=int(quantidade_dias),
                        vezes_ao_dia=int(vezes_ao_dia),
                        horarios=horarios_finais,
                    )
                    st.session_state.remedios.append(novo)
                    st.success("Registro cadastrado com sucesso.")

                salvar_dados(st.session_state.remedios)
                st.session_state.modo_edicao = False
                st.session_state.id_edicao = None
                st.rerun()


# =========================
# Área de listagem
# =========================
with col_dir:
    st.subheader("Lista de tratamentos")

    if not st.session_state.remedios:
        st.info("Nenhum remédio cadastrado ainda.")
    else:
        for remedio in st.session_state.remedios:
            with st.container(border=True):
                c1, c2 = st.columns([3, 1])

                with c1:
                    st.markdown(
                        f"""
                        *Paciente:* {remedio.paciente}  
                        *Remédio:* {remedio.nome_remedio}  
                        *Dosagem:* {remedio.dosagem}  
                        *Início:* {formatar_data_br(remedio.data_inicio_obj())}  
                        *Fim:* {remedio.data_final_str()}  
                        *Vezes ao dia:* {remedio.vezes_ao_dia}  
                        *Horários:* {", ".join(ordenar_horarios(remedio.horarios))}
                        """
                    )

                with c2:
                    if st.button("Editar", key=f"editar_{remedio.id}", use_container_width=True):
                        st.session_state.modo_edicao = True
                        st.session_state.id_edicao = remedio.id
                        st.rerun()

                    if st.button("Excluir", key=f"excluir_{remedio.id}", use_container_width=True):
                        remover_remedio(remedio.id)
                        st.success("Registro excluído com sucesso.")
                        st.rerun()


st.divider()

# =========================
# Planilha do dia
# =========================
st.subheader("Planilha de horários do dia")

col_plan1, col_plan2 = st.columns([1, 2])

with col_plan1:
    dia_planilha = st.date_input("Selecione o dia", value=date.today(), format="DD/MM/YYYY")

with col_plan2:
    st.write("")
    st.write("")
    planilha = gerar_planilha_do_dia(st.session_state.remedios, dia_planilha)
    st.caption(f"Exibindo horários de {formatar_data_br(dia_planilha)}")

if planilha:
    st.dataframe(planilha, use_container_width=True, hide_index=True)
else:
    st.info("Não há remédios programados para esse dia.")


st.divider()

# =========================
# Reorganização por atraso
# =========================
st.subheader("Reorganizar horários em caso de atraso")

if not st.session_state.remedios:
    st.info("Cadastre um tratamento para usar a reorganização de horários.")
else:
    opcoes_reorganizacao = {
        f"{r.paciente} - {r.nome_remedio} (#{r.id})": r.id
        for r in st.session_state.remedios
    }

    col_r1, col_r2, col_r3 = st.columns([2, 1, 1])

    with col_r1:
        escolha_label = st.selectbox(
            "Selecione o tratamento",
            options=list(opcoes_reorganizacao.keys()),
        )
    with col_r2:
        horario_atual_time = st.time_input("Horário atual", value=datetime.now().time().replace(second=0, microsecond=0))
    with col_r3:
        intervalo_minimo = st.number_input(
            "Intervalo mínimo (min)",
            min_value=30,
            max_value=240,
            step=15,
            value=60,
        )

    remedio_id = opcoes_reorganizacao[escolha_label]
    remedio_sel = buscar_remedio_por_id(st.session_state.remedios, remedio_id)

    if remedio_sel:
        st.write(f"Horários atuais: *{', '.join(ordenar_horarios(remedio_sel.horarios))}*")

        if st.button("Reorganizar horários do dia", use_container_width=True):
            horario_atual_str = horario_atual_time.strftime("%H:%M")
            novos_horarios = reorganizar_horarios_do_dia(
                remedio_sel.horarios,
                horario_atual=horario_atual_str,
                intervalo_minimo_min=int(intervalo_minimo),
            )
            remedio_sel.horarios = novos_horarios
            salvar_dados(st.session_state.remedios)

            st.success("Horários reorganizados com sucesso.")
            st.write(f"Novos horários: *{', '.join(novos_horarios)}*")


# =========================
# Rodapé
# =========================
st.divider()
st.caption(
    "Os dados são armazenados localmente em um arquivo JSON (dados_remedios.json). "
    "Para ambientes maiores, recomenda-se usar banco de dados."
)
