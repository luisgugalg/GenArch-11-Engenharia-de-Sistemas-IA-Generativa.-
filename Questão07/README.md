# Lista de Compras - Sistema Acadêmico

## Visão Geral
Sistema desenvolvido para controle de lista de compras com base em previsões mensais e valores reais.

## Arquitetura
- Python
- Streamlit
- Estado em memória (`session_state`)

## Estrutura
- `app.py`
- `requirements.txt`

## Funcionalidades
- Cadastro de produtos
- Atualização de quantidade comprada
- Atualização de preço estimado
- Cálculo automático de variações
- Exibição tabular dos valores previstos e reais

## Modelagem
A modelagem utiliza atributos derivados para simplificar relações:
- evita entidades externas
- reduz complexidade estrutural

## Decisão Arquitetural
A exclusão de marcas:
- simplifica o domínio
- reduz acoplamento
- melhora performance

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
- Os dados ficam armazenados em memória durante a sessão.
- Ao recarregar a aplicação, os dados podem ser perdidos.
