# 🏥 Hospital Control — Sistema de Gestão de Agendamentos

O **Hospital Control** é uma aplicação completa para gestão de agendas hospitalares, desenvolvida para resolver problemas de conflitos de horários e organizar o fluxo de pacientes e médicos. O projeto utiliza uma **arquitetura modular**, separando a lógica de banco de dados, regras de negócio e interface do usuário.

---

## 🚀 Funcionalidades Principais

- **Gestão de Pacientes:** Cadastro completo com validação de CPF único.
- **Corpo Clínico:** Gerenciamento de médicos e suas respectivas especialidades.
- **Agendamento Inteligente:**
  - Verificação em tempo real de conflitos (impede dois agendamentos para o mesmo médico no mesmo horário).
  - Interface intuitiva com busca por CPF.
- **Painel Administrativo (Dashboard):** Visualização de métricas diárias e agenda completa.
- **Cancelamento Seguro:** Sistema de *Soft Delete* que altera o status da consulta sem perder o histórico do banco de dados.

---

## 🛠️ Tecnologias Utilizadas

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.11+ |
| Interface Web | [Streamlit](https://streamlit.io/) |
| Banco de Dados | SQLite (com caminhos absolutos para maior portabilidade) |
| Manipulação de Dados | Pandas |

---

## 📂 Estrutura do Projeto

```
agenda-hospital/
├── app.py              # Interface visual e fluxo de navegação (Streamlit)
├── crud.py             # Lógica de negócio (Create, Read, Update, Delete)
├── database.py         # Configuração e conexão com SQLite
├── popular_banco.py    # Script de semente (Seed) para testes rápidos
└── requirements.txt    # Dependências do projeto
```

---

## 🔧 Como Executar

### 1. Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/agenda-hospital.git
cd agenda-hospital
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Prepare o Banco de Dados

Execute o script para criar as tabelas e popular com médicos fictícios:

```bash
python popular_banco.py
```

### 4. Inicie a Aplicação

```bash
streamlit run app.py
```

---

## 🧠 Decisões Técnicas

> Destaques para recrutadores

- **Caminhos Absolutos:** Implementada lógica no `database.py` para localizar o arquivo `.db` via `os.path.abspath`, evitando erros de "banco não encontrado" comuns em diferentes ambientes de execução.

- **Integridade de Dados:** O sistema utiliza **chaves estrangeiras (Foreign Keys)** para garantir que consultas só existam vinculadas a médicos e pacientes reais.

- **Arquitetura Limpa:** A separação em módulos facilita a manutenção e permite que a interface seja trocada (ex: por uma API FastAPI) sem alterar a lógica de banco de dados.

---

## 👨‍💻 Autor

Desenvolvido por **Jheck** — Estudante de Desenvolvimento de Sistemas e entusiasta de Automação/Hardware.