import sqlite3
import os

# Caminho padrão do banco: hospital.db na pasta do projeto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH_PADRAO = os.path.join(BASE_DIR, "hospital.db")


def caminho_banco():
    """Usa a variável de ambiente AGENDA_DB se existir (útil nos testes)."""
    return os.environ.get("AGENDA_DB", DB_PATH_PADRAO)


def conectar():
    """Retorna uma conexão com o banco de dados."""
    return sqlite3.connect(caminho_banco())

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
    print(f"Banco de dados verificado/criado em: {caminho_banco()}")

if __name__ == "__main__":
    criar_banco()