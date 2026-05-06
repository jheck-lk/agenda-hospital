import sqlite3
import os

# Define o caminho absoluto para o banco de dados
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "hospital.db")

def conectar():
    """Retorna uma conexão com o banco de dados usando o caminho absoluto."""
    return sqlite3.connect(DB_PATH)

def criar_banco():
    """Cria o arquivo de banco de dados e todas as tabelas necessárias."""
    conn = conectar()
    cursor = conn.cursor()

    # 1. Tabela de Pacientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pacientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT UNIQUE NOT NULL,
            telefone TEXT
        )
    ''')

    # 2. Tabela de Médicos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medicos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            especialidade TEXT NOT NULL
        )
    ''')

    # 3. Tabela de Agendamentos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS agendamentos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            paciente_id INTEGER NOT NULL,
            medico_id INTEGER NOT NULL,
            data_hora TEXT NOT NULL,
            status TEXT DEFAULT 'Agendado',
            FOREIGN KEY (paciente_id) REFERENCES pacientes (id),
            FOREIGN KEY (medico_id) REFERENCES medicos (id)
        )
    ''')

    conn.commit()
    conn.close()
    print(f"Banco de dados verificado/criado em: {DB_PATH}")

if __name__ == "__main__":
    criar_banco()