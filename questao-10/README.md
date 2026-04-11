Sistema de Controle de Salas de Reunião


📌 Descrição

O Sistema de Controle de Salas de Reunião é uma aplicação web desenvolvida em Python utilizando o framework Streamlit, com o objetivo de facilitar a gestão de salas de reunião dentro de uma empresa.

A aplicação permite cadastrar funcionários e salas, além de gerenciar o agendamento de reuniões, evitando conflitos de horário e otimizando o uso dos espaços disponíveis.

🎯 Objetivo

O sistema foi desenvolvido para resolver o problema de organização de reuniões corporativas, garantindo:

Controle eficiente do uso das salas
Evitar conflitos de horários
Facilidade no gerenciamento de reuniões
Melhor organização do ambiente corporativo
🚀 Funcionalidades
👤 Cadastro de Funcionários

Permite cadastrar funcionários com:

Nome
Cargo
Ramal

Os funcionários cadastrados podem ser responsáveis por reuniões.

🏢 Cadastro de Salas

Permite cadastrar salas informando:

Número ou nome da sala
Quantidade de lugares

O sistema impede o cadastro de salas duplicadas.

📅 Agendamento de Reuniões

Permite agendar reuniões com:

Assunto
Data
Horário de início e fim
Funcionário responsável
Sala

✔ Validações importantes:

Não permite horários inválidos (início >= fim)
Verifica conflitos de agendamento na mesma sala
📋 Listagem de Reuniões

Exibe todas as reuniões organizadas por:

Data
Horário
Sala
Responsável
Assunto
✏️ Edição de Reuniões

Permite alterar:

Assunto
Data
Horário
Funcionário
Sala

✔ O sistema continua validando conflitos após edição.

❌ Exclusão de Reuniões

Permite remover reuniões do sistema de forma simples.

🔄 Realocação de Reuniões

Permite alterar:

Data
Horário
Sala

✔ Ideal para reorganização de agendas.

🔍 Consulta de Salas Livres

Permite verificar quais salas estão disponíveis com base em:

Data
Intervalo de horário
🧠 Regras de Negócio
Uma sala não pode ter duas reuniões no mesmo horário
O horário de início deve ser menor que o horário de fim
Funcionários e salas devem existir antes do agendamento
Não é permitido cadastrar duas salas com o mesmo nome
🛠 Tecnologias Utilizadas
Python 3
Streamlit
Dataclasses
Typing
Programação Orientada a Objetos (POO)
📂 Estrutura do Projeto
projeto-salas-reuniao/
│
├── app.py              # Aplicação principal (Streamlit)
├── README.md           # Documentação do projeto
└── requirements.txt    # Dependências do projeto
▶️ Como Executar o Projeto
1. Clone o repositório
git clone https://github.com/seu-usuario/seu-repositorio.git
cd projeto-salas-reuniao
2. Crie um ambiente virtual (opcional, mas recomendado)
python -m venv venv

Ative o ambiente:

Windows

venv\Scripts\activate

Linux/Mac

source venv/bin/activate
3. Instale as dependências
pip install -r requirements.txt
4. Execute a aplicação
streamlit run app.py
5. Acesse no navegador

O Streamlit abrirá automaticamente ou acesse:

http://localhost:8501
🧪 Dados Iniciais

O sistema já inicia com alguns dados cadastrados automaticamente:

Funcionários:
Patrícia (Gerente Administrativa)
Carlos (Analista)
Salas:
Sala 1 (6 lugares)
Sala 2 (10 lugares)
Sala 3 (20 lugares)
📊 Modelagem do Sistema

O sistema é baseado em três entidades principais:

Funcionário
Sala
Reunião

A classe SistemaReservas é responsável por gerenciar toda a lógica da aplicação, incluindo:

Cadastro
Validação
Conflitos de horário
Manipulação de dados
⚠️ Possíveis Melhorias Futuras
Persistência em banco de dados (SQLite, PostgreSQL)
Sistema de login e autenticação
Notificações de reuniões
Exportação de relatórios
Integração com calendário (Google Calendar)
📸 Interface

A interface foi construída com Streamlit, organizada em abas:

Funcionários
Salas
Agendamentos
Edição/Exclusão
Realocação
Consulta de salas livres
Reuniões agendadas
👨‍💻 Autor

Projeto desenvolvido para fins acadêmicos.

📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar e modificar.
