🧠 Engenharia de Sistemas com IA Generativa — GenArch-11

O GenArch-11 é um ecossistema de desenvolvimento que integra os princípios da Engenharia de Software com o potencial da Inteligência Artificial Generativa.

O projeto consiste na concepção, modelagem e implementação de 11 aplicações independentes, desenvolvidas em Python com interface interativa em Streamlit.

🚀 Diferencial

O principal destaque deste repositório é a abordagem Doc-to-Code:

Cada aplicação é construída a partir de uma análise rigorosa de requisitos e modelagem UML, que são utilizadas como prompts estruturados para geração de código assistida por IA.

Essa metodologia garante maior:

Consistência arquitetural
Clareza na lógica de negócio
Produtividade no desenvolvimento

📦 Escopo das Aplicações

Para cada um dos 11 sistemas, o projeto contempla:

📋 Levantamento de Requisitos

Definição detalhada de:
  Requisitos Funcionais (RF)
  Requisitos Não Funcionais (RNF)

🧩 Modelagem UML

Diagramas de classes
  Estruturação da lógica de negócio
  Definição de relacionamentos entre entidades

🤖 Desenvolvimento Assistido por IA

Implementação em Python
  Uso de técnicas avançadas de Prompt Engineering
  Apoio da IA na geração, refatoração e automação de lógica complexa

🎨 Interface de Usuário

  Front-end reativo com Streamlit
  Dashboards interativos

🛠️ Tecnologias Utilizadas

Linguagem: Python 3.14.0
Framework Web: Streamlit
Modelagem: Mermaid.js / UML
IA Generativa: Aplicada na geração e otimização de código

📂 Estrutura das Questões

O projeto é composto por 11 aplicações independentes, baseadas em cenários reais de modelagem orientada a objetos, com foco em identificação de classes, atributos, métodos e relacionamentos.

| Questão | Tema                      | Descrição                                                    | Diretório     |
| ------- | ------------------------- | ------------------------------------------------------------ | ------------- |
| 01      | Conta de Luz              | Controle de consumo mensal e análise de maior/menor consumo  | `questao-01/` |
| 02      | TextoSaída                | Configuração de exibição de texto (cor, tamanho, componente) | `questao-02/` |
| 03      | Boneco em Movimento       | Controle de posição e direção em um plano cartesiano         | `questao-03/` |
| 04      | Horário de Remédios       | Controle de horários, dosagem e reorganização diária         | `questao-04/` |
| 05      | Gastos Diários            | Registro e análise de gastos mensais por tipo e pagamento    | `questao-05/` |
| 06      | Comanda Eletrônica (PDV)  | Registro de consumo e cálculo de valor total                 | `questao-06/` |
| 07      | Lista de Compras          | Planejamento mensal de compras com variações de quantidade   | `questao-07/` |
| 08      | Coleção de CDs            | Cadastro simples de CDs por artista e ano                    | `questao-08/` |
| 09      | Coleção de CDs (Avançado) | CDs com múltiplos artistas, músicas e relatórios             | `questao-09/` |
| 10      | Sala de Reunião           | Controle de agendamento e disponibilidade de salas           | `questao-10/` |
| 11      | Herança                   | Generalização entre Cliente e Funcionário com POO            | `questao-11/` |



📌 Estrutura de cada questão

Cada diretório segue o padrão:

bash
questao-XX/
├── app.py
├── README.md
└── requirements.txt


▶️ Execução

Exemplo com a questão 11 - Vai se repetir com as demais questões. 

bash
cd questao-11
pip install -r requirements.txt
streamlit run app.py


👨‍💻 Autor

Luís Gustavo
Desenvolvedor Júnior | Acadêmico de Análise e Desenvolvimento de Sistemas e Cybersecurity. 

Focado no ecossistema Python e na integração de Inteligência Artificial com aplicações interativas.
