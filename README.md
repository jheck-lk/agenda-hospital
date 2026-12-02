# Agenda Hospital

Sistema de agendamento de consultas para hospital ou clínica. Cadastra pacientes e
médicos e marca consultas sem deixar o mesmo médico com dois pacientes no mesmo horário.

Feito em Python, com interface em Streamlit e banco SQLite.

## O que ele faz

- **Pacientes:** cadastro com nome, CPF e telefone. Não aceita CPF repetido.
- **Médicos:** lista do corpo clínico com a especialidade de cada um.
- **Agendamento:** busca o paciente pelo CPF, escolhe médico, data e hora. Se o horário já estiver ocupado, o sistema avisa e não marca.
- **Agenda do dia:** mostra as consultas de uma data e o resumo na tela inicial.
- **Cancelamento:** a consulta cancelada continua no histórico, só muda de status.

## Como rodar

Precisa do Python 3.11 ou mais novo.

```bash
git clone https://github.com/jheck-lk/agenda-hospital.git
cd agenda-hospital
pip install -r requirements.txt
python popular_banco.py   # cria o banco e cadastra médicos de exemplo
streamlit run app.py
```

O banco (`hospital.db`) é criado sozinho na primeira vez e não vai para o GitHub.

## Como está organizado

| Arquivo | Para que serve |
|---|---|
| `app.py` | Telas e navegação (Streamlit) |
| `crud.py` | Regras: cadastrar, buscar, agendar, cancelar, remarcar |
| `database.py` | Cria as tabelas e abre a conexão com o SQLite |
| `popular_banco.py` | Cadastra médicos de exemplo para testar |

A interface fica separada das regras e do banco. Dá para trocar o Streamlit por uma
API (FastAPI, por exemplo) sem mexer em `crud.py` nem em `database.py`.

## Decisões

- **Conflito de horário:** antes de agendar ou remarcar, o sistema confere se o médico já tem consulta ativa naquele horário.
- **Chaves estrangeiras:** toda consulta aponta para um paciente e um médico que existem.
- **Caminho do banco:** o `database.py` acha o arquivo pelo caminho da própria pasta, então funciona de qualquer lugar de onde o app for aberto.

## Autor

Diogo Alves ([@jheck-lk](https://github.com/jheck-lk))

## Licença

MIT. Veja [LICENSE](LICENSE).
