import streamlit as st
import pandas as pd
from datetime import datetime
import database
import crud

# Inicializa o banco
database.criar_banco()

st.set_page_config(page_title="Agenda Hospital", layout="wide", page_icon="🏥")

# Menu de Abas (Organização por abas)
tab_home, tab_agendar, tab_agenda_total, tab_pacientes, tab_medicos = st.tabs([
    "🏠 Home", "🗓️ Novo Agendamento", "📋 Ver Agenda", "👥 Pacientes", "👨‍⚕️ Médicos"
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
                cpf_busca = st.text_input("CPF do Paciente")
                paciente = crud.buscar_paciente_por_cpf(cpf_busca)
                if paciente: st.success(f"Paciente: {paciente[1]}")
            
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

# --- ABA AGENDA TOTAL: Gestão e Cancelamento ---
with tab_agenda_total:
    st.subheader("Gestão de Agendamentos")
    data_filtro = st.date_input("Filtrar por data", datetime.today())
    
    agenda = crud.listar_consultas_dia(data_filtro.strftime("%Y-%m-%d"))
    
    if agenda:
        df_agenda = pd.DataFrame(agenda, columns=["ID", "Paciente", "Médico", "Data/Hora", "Status"])
        st.dataframe(df_agenda, use_container_width=True, hide_index=True)
        
        st.divider()
        st.subheader("🚫 Cancelar Consulta")
        id_cancel = st.number_input("Digite o ID do agendamento para cancelar", min_value=1, step=1)
        if st.button("Executar Cancelamento", type="secondary"):
            crud.cancelar_agendamento(id_cancel)
            st.success(f"Consulta ID {id_cancel} cancelada com sucesso!")
            st.rerun()
    else:
        st.info("Nenhuma consulta encontrada para esta data.")

# --- ABA PACIENTES: Cadastro ---
with tab_pacientes:
    st.subheader("Cadastro de Pacientes")
    with st.form("form_paci"):
        nome_p = st.text_input("Nome Completo")
        cpf_p = st.text_input("CPF")
        tel_p = st.text_input("Telefone")
        if st.form_submit_button("Salvar Registro"):
            if crud.salvar_paciente(nome_p, cpf_p, tel_p): st.success("Paciente salvo!")
            else: st.error("Erro: CPF já existe.")

# --- ABA MÉDICOS: Visualização ---
with tab_medicos:
    st.subheader("Corpo Clínico")
    medicos_lista = crud.listar_medicos()
    if medicos_lista:
        df_m = pd.DataFrame(medicos_lista, columns=["ID", "Nome", "Especialidade"])
        st.table(df_m)