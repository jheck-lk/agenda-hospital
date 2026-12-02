import pytest

import crud
import database

CPF_OK = "529.982.247-25"
CPF_OK_2 = "111.444.777-35"


def criar_paciente_e_medico():
    crud.salvar_paciente("Maria Silva", CPF_OK, "11999990000")
    crud.cadastrar_medico("Dr. Teste", "Clínica Geral")
    paciente = crud.buscar_paciente_por_cpf(CPF_OK)
    medico = crud.listar_medicos()[0]
    return paciente[0], medico[0]


# --- Banco ---

def test_banco_usa_variavel_de_ambiente(tmp_path):
    assert database.caminho_banco() == str(tmp_path / "teste.db")
    assert (tmp_path / "teste.db").exists()


# --- CPF ---

@pytest.mark.parametrize("cpf", ["529.982.247-25", "52998224725", " 529 982 247 25 ", "111.444.777-35"])
def test_cpf_valido(cpf):
    assert crud.cpf_valido(cpf)


@pytest.mark.parametrize("cpf", ["529.982.247-24", "123", "", None, "111.111.111-11", "abc.def.ghi-jk", "5299822472599"])
def test_cpf_invalido(cpf):
    assert not crud.cpf_valido(cpf)


def test_salvar_paciente_guarda_so_numeros():
    sucesso, _ = crud.salvar_paciente("Maria Silva", CPF_OK, "11999990000")
    assert sucesso
    paciente = crud.buscar_paciente_por_cpf("52998224725")
    assert paciente[2] == "52998224725"


def test_busca_aceita_cpf_com_ou_sem_pontuacao():
    crud.salvar_paciente("Maria Silva", "52998224725", "")
    assert crud.buscar_paciente_por_cpf(CPF_OK)[1] == "Maria Silva"
    assert crud.buscar_paciente_por_cpf("52998224725")[1] == "Maria Silva"


def test_busca_com_cpf_invalido_devolve_none():
    assert crud.buscar_paciente_por_cpf("123") is None


def test_nao_salva_cpf_invalido():
    sucesso, msg = crud.salvar_paciente("João", "123.456.789-00", "")
    assert not sucesso
    assert "inválido" in msg


def test_nao_salva_cpf_repetido_mesmo_com_outra_pontuacao():
    assert crud.salvar_paciente("Maria", CPF_OK, "")[0]
    sucesso, msg = crud.salvar_paciente("Outra Maria", "52998224725", "")
    assert not sucesso
    assert "Já existe" in msg


def test_nao_salva_sem_nome():
    sucesso, _ = crud.salvar_paciente("   ", CPF_OK, "")
    assert not sucesso


# --- Agendamento ---

def test_agendar_e_listar_no_dia():
    pac, med = criar_paciente_e_medico()
    sucesso, _ = crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    assert sucesso
    consultas = crud.listar_consultas_dia("2030-01-10")
    assert len(consultas) == 1
    assert consultas[0][1] == "Maria Silva"
    assert consultas[0][4] == "Agendado"


def test_conflito_de_horario():
    pac, med = criar_paciente_e_medico()
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    sucesso, _ = crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    assert not sucesso


def test_horario_liberado_depois_de_cancelar():
    pac, med = criar_paciente_e_medico()
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    crud.cancelar_agendamento(1)
    sucesso, _ = crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    assert sucesso


# --- Cancelamento ---

def test_cancelar_consulta_existente():
    pac, med = criar_paciente_e_medico()
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    sucesso, msg = crud.cancelar_agendamento(1)
    assert sucesso
    assert "cancelada" in msg
    assert crud.buscar_agendamento(1)[5] == "Cancelado"


def test_cancelar_id_inexistente():
    sucesso, msg = crud.cancelar_agendamento(999)
    assert not sucesso
    assert "Não existe" in msg


def test_cancelar_duas_vezes():
    pac, med = criar_paciente_e_medico()
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    crud.cancelar_agendamento(1)
    sucesso, msg = crud.cancelar_agendamento(1)
    assert not sucesso
    assert "já estava cancelada" in msg


# --- Remarcação ---

def test_remarcar_consulta():
    pac, med = criar_paciente_e_medico()
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    medico_id = crud.buscar_agendamento(1)[2]
    sucesso, _ = crud.remarcar_agendamento(1, "2030-01-11 14:00", medico_id)
    assert sucesso
    assert crud.buscar_agendamento(1)[4] == "2030-01-11 14:00"


def test_remarcar_para_horario_ocupado():
    pac, med = criar_paciente_e_medico()
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    crud.agendar_consulta(pac, med, "2030-01-10 10:00")
    sucesso, _ = crud.remarcar_agendamento(1, "2030-01-10 10:00", med)
    assert not sucesso
    assert crud.buscar_agendamento(1)[4] == "2030-01-10 09:00"


def test_remarcar_id_inexistente():
    sucesso, _ = crud.remarcar_agendamento(999, "2030-01-10 10:00", 1)
    assert not sucesso


def test_nao_remarca_consulta_cancelada():
    pac, med = criar_paciente_e_medico()
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    crud.cancelar_agendamento(1)
    sucesso, _ = crud.remarcar_agendamento(1, "2030-01-11 09:00", med)
    assert not sucesso


# --- Agenda por médico ---

def test_agenda_por_medico_ordenada_e_separada():
    pac, med = criar_paciente_e_medico()
    crud.cadastrar_medico("Dra. Outra", "Pediatria")
    crud.agendar_consulta(pac, med, "2030-01-12 08:00")
    crud.agendar_consulta(pac, med, "2030-01-10 09:00")
    crud.agendar_consulta(pac, 2, "2030-01-10 09:00")
    agenda = crud.listar_agenda_por_medico(med)
    assert [c[0] for c in agenda] == ["2030-01-10 09:00", "2030-01-12 08:00"]
    assert len(crud.listar_agenda_por_medico(2)) == 1


def test_agenda_de_medico_sem_consultas():
    crud.cadastrar_medico("Dr. Livre", "Ortopedia")
    assert crud.listar_agenda_por_medico(1) == []
