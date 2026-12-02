# Agenda Hospital

[![Testes](https://github.com/jheck-lk/agenda-hospital/actions/workflows/testes.yml/badge.svg)](https://github.com/jheck-lk/agenda-hospital/actions/workflows/testes.yml)

Sistema de agendamento de consultas para hospital ou clínica. Cadastra pacientes e
médicos e marca consultas sem deixar o mesmo médico com dois pacientes no mesmo horário.

Feito em Python, com interface em Streamlit e banco SQLite.

![Tela inicial](docs/tela-inicial.png)

## O que ele faz

- **Pacientes:** cadastro com nome, CPF e telefone. O CPF é conferido pelos dígitos verificadores, pode ser digitado com ou sem pontos e traço, e fica guardado só com os números. Não aceita CPF repetido.
- **Médicos:** lista do corpo clínico com a especialidade de cada um.
- **Agendamento:** busca o paciente pelo CPF, escolhe médico, data e hora. Se o horário já estiver ocupado, o sistema avisa e não marca.
- **Agenda do dia:** mostra as consultas de uma data e o resumo na tela inicial.
- **Agenda por médico:** escolhe um médico e vê todas as consultas dele em ordem de data. As canceladas ficam escondidas, com opção de mostrar.
- **Remarcação:** pelo ID da consulta, escolhe nova data e hora. O sistema confere se o médico está livre no novo horário.
- **Cancelamento:** a consulta cancelada continua no histórico, só muda de status. Se o ID não existir ou a consulta já estiver cancelada, a tela avisa.

![Agendamento](docs/agendamento.png)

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
Para usar outro arquivo, defina a variável `AGENDA_DB` com o caminho desejado.

## Testes

Os testes ficam em `tests/` e cobrem as regras do `crud.py`: CPF, agendamento,
conflito de horário, cancelamento, remarcação e agenda por médico. Cada teste usa
um banco temporário, então o `hospital.db` não é tocado.

```bash
pip install pytest
pytest
```

Os testes também rodam no GitHub Actions a cada push.

## Como está organizado

| Arquivo | Para que serve |
|---|---|
| `app.py` | Telas e navegação (Streamlit) |
| `crud.py` | Regras: cadastrar, buscar, agendar, cancelar, remarcar |
| `database.py` | Cria as tabelas e abre a conexão com o SQLite |
| `popular_banco.py` | Cadastra médicos de exemplo para testar |
| `tests/` | Testes automáticos (pytest) |
| `docs/` | Imagens usadas neste README |

A interface fica separada das regras e do banco. Dá para trocar o Streamlit por uma
API (FastAPI, por exemplo) sem mexer em `crud.py` nem em `database.py`.

## Decisões

- **Conflito de horário:** antes de agendar ou remarcar, o sistema confere se o médico já tem consulta ativa naquele horário.
- **Chaves estrangeiras:** toda consulta aponta para um paciente e um médico que existem.
- **Caminho do banco:** o `database.py` acha o arquivo pelo caminho da própria pasta, então funciona de qualquer lugar de onde o app for aberto. A variável `AGENDA_DB` troca o arquivo, o que os testes usam.
- **Respostas do `crud.py`:** salvar paciente, agendar, cancelar e remarcar devolvem `(sucesso, mensagem)`, e a tela só mostra o que veio de lá.

## Autor

Diogo Alves ([@jheck-lk](https://github.com/jheck-lk))

## Licença

MIT. Veja [LICENSE](LICENSE).
