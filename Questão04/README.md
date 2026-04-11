# Controle de Horários de Remédios

## Resumo da proposta
Esta aplicação web foi desenvolvida em Python com Streamlit para controlar horários de remédios.  
Ela permite cadastrar tratamentos informando paciente, nome do remédio, dosagem, data de início, quantidade de dias e quantidade de vezes ao dia.

Com base nesses dados, o sistema sugere horários, permite que o usuário escolha os melhores horários, mostra a data final do tratamento, exibe uma planilha diária de administração e reorganiza os horários do dia em caso de atraso.

---

## Funcionalidades principais
- Cadastro de remédios e tratamentos
- Sugestão automática de horários com base na frequência diária
- Seleção manual dos melhores horários
- Exibição da data final do tratamento
- Listagem dos registros cadastrados
- Edição de registros
- Exclusão de registros
- Geração de planilha diária de horários
- Reorganização dos horários em caso de atraso
- Armazenamento local dos dados em arquivo JSON

---

## Tecnologias usadas
- Python 3
- Streamlit
- Dataclasses
- JSON para persistência local dos dados

---

## Estrutura do projeto
```text
projeto/
├── app.py
├── requirements.txt
├── README.md
└── dados_remedios.json
```

---

## Instruções para executar

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Execute a aplicação
```bash
streamlit run app.py
```

---

## Observações
- Os dados são armazenados localmente no arquivo `dados_remedios.json`.
- Se o arquivo não existir, ele será criado automaticamente durante o uso da aplicação.
- Para projetos maiores, recomenda-se utilizar banco de dados.
