# Sistema de Conta de Luz

## Visão Geral
Sistema acadêmico para controle de contas de luz com foco em modelagem orientada a objetos e análise de consumo, permitindo identificar meses de maior e menor consumo energético.

## Tecnologias Utilizadas
- Python
- Streamlit
- Pandas (opcional para visualização)

## Modelagem
A abordagem orientada a objetos permitiu encapsular os dados da ContaDeLuz e centralizar as regras de negócio na classe SistemaContas. Isso simplifica diretamente a lógica de identificação de maior e menor consumo, garantindo coesão e separação de responsabilidades.

## Estrutura do Projeto
```text
projeto/
├── app.py
├── README.md
└── requirements.txt
```

## Execução

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Execute a aplicação
```bash
streamlit run app.py
```

## Observações
- Os dados ficam armazenados em memória com `st.session_state`.
- Ao recarregar a aplicação, os dados podem ser perdidos.
