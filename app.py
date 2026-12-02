import streamlit as st
import pandas as pd
from datetime import datetime
import database
import crud

# Inicializa o banco
database.criar_banco()

st.set_page_config(page_title="Agenda Hospital", layout="wide", page_icon="🏥")

# Mensagem que precisa sobreviver ao st.rerun()
def avisar(sucesso, msg):
    st.session_state["aviso"] = (sucesso, msg)

def mostrar_aviso():
    aviso = st.session_state.pop("aviso", None)
    if aviso:
        sucesso, msg = aviso
        if sucesso: st.success(msg)
        else: st.error(msg)

# Menu de Abas (Organização por abas)
tab_home, tab_agendar, tab_agenda_total, tab_agenda_medico, tab_pacientes, tab_medicos = st.tabs([
    "🏠 Home", "🗓️ Novo Agendamento", "📋 Ver Agenda", "🩺 Agenda por Médico", "👥 Pacientes", "👨‍⚕️ Médicos"
])

# --- ABA HOME: Dashboard ---
with tab_home:
    st.header("📊 Resumo do Hospital")
    col1, col2, col3 = st.columns(3)
    
    hoje = datetime.now().strftime("%Y-%m-%d")
    consultas_hoje = crud.listar_consultas_dia(hoje)
    medicos = crud.listar_medicos()
    
    col1.metric("Consultas Hoje", len(consultas_hoje))
    col2.metric("Médicos Ativos", len(medicos))
    col3.metric("Status", "Sistema Online")

# --- ABA AGENDAR: Agendamento ---
with tab_agendar:
    st.subheader("Marcar Nova Consulta")
    with st.container(border=True):
        medicos_db = crud.listar_medicos()
        if not medicos_db:
            st.warning("Cadastre médicos na aba ao lado primeiro.")
        else:
            c1, c2 = st.columns(2)
            with c1:
                cpf_busca = st.text_input("CPF do Paciente", placeholder="000.000.000-00")
                paciente = None
                if cpf_busca:
                    if not crud.cpf_valido(cpf_busca):
                        st.error("CPF inválido.")
                    else:
                        paciente = crud.buscar_paciente_por_cpf(cpf_busca)
                        if paciente: st.success(f"Paciente: {paciente[1]}")
                        else: st.warning("Nenhum paciente com este CPF. Cadastre na aba Pacientes.")
            
            with c2:
                dict_meds = {f"{m[1]} ({m[2]})": m[0] for m in medicos_db}
                med_nome = st.selectbox("Selecione o Médico", list(dict_meds.keys()))
            
            d_con = st.date_input("Data", min_value=datetime.today())
            h_con = st.time_input("Hora")
            
            if st.button("Confirmar Agendamento", use_container_width=True):
                if paciente:
                    data_hora = f"{d_con} {h_con.strftime('%H:%M')}"
                    sucesso, msg = crud.agendar_consulta(paciente[0], dict_meds[med_nome], data_hora)
                    if sucesso: st.success(msg)
                    else: st.error(msg)
                else: st.warning("Busque um paciente pelo CPF.")

# --- ABA AGENDA TOTAL: Gestão, Cancelamento e Remarcação ---
with tab_agenda_total:
    st.subheader("Gestão de Agendamentos")
    mostrar_aviso()
    data_filtro = st.date_input("Filtrar por data", datetime.today())

    agenda = crud.listar_consultas_dia(data_filtro.strftime("%Y-%m-%d"))

    if agenda:
        df_agenda = pd.DataFrame(agenda, columns=["ID", "Paciente", "Médico", "Data/Hora", "Status"])
        st.dataframe(df_agenda, use_container_width=True, hide_index=True)
    else:
        st.info("Nenhuma consulta encontrada para esta data.")

    st.divider()
    col_cancel, col_remarcar = st.columns(2)

    with col_cancel:
        st.subheader("🚫 Cancelar Consulta")
        id_cancel = st.number_input("ID do agendamento", min_value=1, step=1, key="id_cancel")
        if st.button("Executar Cancelamento", type="secondary"):
            avisar(*crud.cancelar_agendamento(int(id_cancel)))
            st.rerun()

    with col_remarcar:
        st.subheader("🔁 Remarcar Consulta")
        id_rem = st.number_input("ID do agendamento", min_value=1, step=1, key="id_rem")
        consulta = crud.buscar_agendamento(int(id_rem))
        if consulta is None:
            st.caption("Nenhuma consulta com este ID.")
        else:
            _, nome_pac, medico_id, nome_med, data_hora_atual, status = consulta
            st.caption(f"{nome_pac} com {nome_med}, marcada para {data_hora_atual} ({status})")
            nova_data = st.date_input("Nova data", min_value=datetime.today(), key="nova_data")
            nova_hora = st.time_input("Nova hora", key="nova_hora")
            if st.button("Confirmar Remarcação"):
                nova_data_hora = f"{nova_data} {nova_hora.strftime('%H:%M')}"
                avisar(*crud.remarcar_agendamento(int(id_rem), nova_data_hora, medico_id))
                st.rerun()

# --- ABA AGENDA POR MÉDICO ---
with tab_agenda_medico:
    st.subheader("Agenda por Médico")
    medicos_ag = crud.listar_medicos()
    if not medicos_ag:
        st.info("Nenhum médico cadastrado.")
    else:
        opcoes = {f"{m[1]} ({m[2]})": m[0] for m in medicos_ag}
        escolhido = st.selectbox("Médico", list(opcoes.keys()), key="medico_agenda")
        mostrar_canceladas = st.checkbox("Mostrar consultas canceladas")
        consultas_med = crud.listar_agenda_por_medico(opcoes[escolhido])
        if not mostrar_canceladas:
            consultas_med = [c for c in consultas_med if c[2] != "Cancelado"]
        if consultas_med:
            df_med = pd.DataFrame(consultas_med, columns=["Data/Hora", "Paciente", "Status"])
            st.dataframe(df_med, use_container_width=True, hide_index=True)
        else:
            st.info("Nenhuma consulta para este médico.")

# --- ABA PACIENTES: Cadastro ---
with tab_pacientes:
    st.subheader("Cadastro de Pacientes")
    with st.form("form_paci"):
        nome_p = st.text_input("Nome Completo")
        cpf_p = st.text_input("CPF", placeholder="000.000.000-00")
        tel_p = st.text_input("Telefone")
        if st.form_submit_button("Salvar Registro"):
            sucesso, msg = crud.salvar_paciente(nome_p, cpf_p, tel_p)
            if sucesso: st.success(msg)
            else: st.error(msg)

# --- ABA MÉDICOS: Visualização ---
with tab_medicos:
    st.subheader("Corpo Clínico")
    medicos_lista = crud.listar_medicos()
    if medicos_lista:
        df_m = pd.DataFrame(medicos_lista, columns=["ID", "Nome", "Especialidade"])
        st.table(df_m)