import sqlite3
import database

def conectar():
    return database.conectar()
# --- FUNÇÕES DE PACIENTE ---

def salvar_paciente(nome, cpf, telefone):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO pacientes (nome, cpf, telefone) VALUES (?, ?, ?)", 
                       (nome, cpf, telefone))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False # CPF já cadastrado
    finally:
        conn.close()

def buscar_paciente_por_cpf(cpf):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pacientes WHERE cpf = ?", (cpf,))
    paciente = cursor.fetchone()
    conn.close()
    return paciente

def atualizar_paciente(id, novo_telefone):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE pacientes SET telefone = ? WHERE id = ?", (novo_telefone, id))
    conn.commit()
    conn.close()

# --- FUNÇÕES DE MÉDICO ---

def cadastrar_medico(nome, especialidade):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO medicos (nome, especialidade) VALUES (?, ?)", (nome, especialidade))
    conn.commit()
    conn.close()

def listar_medicos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM medicos")
    medicos = cursor.fetchall()
    conn.close()
    # Garante retorno de lista vazia se não houver médicos
    return medicos if medicos else []

# --- FUNÇÕES DE AGENDAMENTO ---

def verificar_conflito(medico_id, data_hora):
    conn = conectar()
    cursor = conn.cursor()
    # Verifica apenas agendamentos que não estão cancelados
    cursor.execute("""
        SELECT id FROM agendamentos 
        WHERE medico_id = ? AND data_hora = ? AND status != 'Cancelado'
    """, (medico_id, data_hora))
    conflito = cursor.fetchone()
    conn.close()
    return conflito is not None

def agendar_consulta(paciente_id, medico_id, data_hora):
    if verificar_conflito(medico_id, data_hora):
        return False, "O médico já possui um compromisso neste horário."
    
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO agendamentos (paciente_id, medico_id, data_hora) VALUES (?, ?, ?)",
                   (paciente_id, medico_id, data_hora))
    conn.commit()
    conn.close()
    return True, "Agendamento realizado com sucesso!"

def listar_consultas_dia(data):
    conn = conectar()
    cursor = conn.cursor()
    try:
        query = """
            SELECT a.id, p.nome, m.nome, a.data_hora, a.status 
            FROM agendamentos a
            JOIN pacientes p ON a.paciente_id = p.id
            JOIN medicos m ON a.medico_id = m.id
            WHERE a.data_hora LIKE ?
        """
        cursor.execute(query, (f"{data}%",))
        resultado = cursor.fetchall()
        # CORREÇÃO: Sempre retorna uma lista, mesmo que vazia
        return resultado if resultado else []
    except Exception as e:
        print(f"Erro ao buscar agenda: {e}")
        return []
    finally:
        conn.close()

def cancelar_agendamento(id_agendamento):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE agendamentos SET status = 'Cancelado' WHERE id = ?", (id_agendamento,))
    conn.commit()
    conn.close()

def remarcar_agendamento(id_agendamento, nova_data_hora, medico_id):
    if verificar_conflito(medico_id, nova_data_hora):
        return False, "O novo horário escolhido já está ocupado."
    
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE agendamentos SET data_hora = ? WHERE id = ?", (nova_data_hora, id_agendamento))
    conn.commit()
    conn.close()
    return True, "Consulta remarcada com sucesso!"

def listar_agenda_por_medico(medico_id):
    conn = conectar()
    cursor = conn.cursor()
    query = """
        SELECT a.data_hora, p.nome, a.status 
        FROM agendamentos a
        JOIN pacientes p ON a.paciente_id = p.id
        WHERE a.medico_id = ?
        ORDER BY a.data_hora ASC
    """
    cursor.execute(query, (medico_id,))
    resultado = cursor.fetchall()
    conn.close()
    return resultado if resultado else []