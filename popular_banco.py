import crud
import database

# Garante que o banco e as tabelas existam
database.criar_banco()

# Lista de médicos fictícios
medicos_exemplo = [
    ("Dr. Arnaldo Souza", "Cardiologia"),
    ("Dra. Beatriz Helena", "Pediatria"),
    ("Dr. Carlos Alberto", "Ortopedia"),
    ("Dra. Daniela Martins", "Clínica Geral"),
    ("Dr. Eduardo Rocha", "Neurologia"),
    ("Dra. Fernanda Lima", "Dermatologia")
]

print("Cadastrando médicos...")

for nome, especialidade in medicos_exemplo:
    # Como não criei uma função de verificação de arquivos duplicados
    #vou apenas listar os que existem para não repetir toda vez que rodar
    medicos_existentes = [m[1] for m in crud.listar_medicos()]
    
    if nome not in medicos_existentes:
        crud.cadastrar_medico(nome, especialidade)
        print(f"✅ {nome} ({especialidade}) cadastrado!")
    else:
        print(f"⚠️ {nome} já consta no sistema.")

print("\nConcluído! Agora você já pode agendar consultas no app.py.")