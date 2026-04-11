# Comanda Eletrônica - Padaria Doce Sabor

## Objetivo da Aplicação

Esta aplicação foi desenvolvida em Python com Streamlit para representar o funcionamento de uma comanda eletrônica em um cenário de padaria. O sistema permite cadastrar produtos, abrir comandas, registrar itens consumidos, calcular subtotais e obter o valor total da compra no momento do fechamento.

## Descrição do Problema Resolvido

No contexto da questão 06, a padaria Doce Sabor utiliza comandas numeradas para registrar os produtos consumidos pelos clientes. Durante o atendimento, os itens são lançados com base no produto e na quantidade solicitada. No caixa, a comanda é consultada para calcular o total da compra de acordo com o valor unitário de cada produto.

A aplicação resolve esse fluxo de forma simples, organizada e funcional, utilizando armazenamento em memória e interface web interativa.

## Funcionalidades

- cadastro de produtos com nome e valor unitário
- criação de comandas com numeração
- adição de itens à comanda
- registro de quantidade por produto
- listagem dos itens registrados
- cálculo automático de subtotal por item
- cálculo do valor total da comanda
- edição da quantidade de itens lançados
- remoção de itens da comanda
- finalização da comanda no fechamento da compra
- bloqueio de edição após a finalização

## Tecnologias Utilizadas

- Python
- Streamlit

## Estrutura Básica do Projeto

```bash
projeto/
├── app.py
└── README.md
```

## Como Executar

### 1. Instale o Streamlit
```bash
pip install streamlit
```

### 2. Execute a aplicação
```bash
streamlit run app.py
```

## Observações
- Os dados ficam armazenados em memória durante a sessão.
- Ao reiniciar a aplicação, os dados cadastrados são perdidos.
