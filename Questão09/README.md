# Coleções Variação A

## Visão geral

Este projeto apresenta uma solução acadêmica para o cenário **Coleções Variação A**, com foco no cadastro e consulta de informações relacionadas a **CDs, músicos e faixas**.

A aplicação foi construída em **Python com Streamlit**, utilizando armazenamento **volátil em sessão** (st.session_state), sem uso de banco de dados.

---

## Objetivo da aplicação

A aplicação permite:

- Cadastro de músicos
- Cadastro de faixas (título e tempo)
- Cadastro de CDs (associando músicos e faixas)
- Marcar CDs como coletânea
- Relatórios dinâmicos:
  - Músico × Discos
  - Faixa × Discos

---

## Estrutura do projeto

```
colecoes-variacao-a/
├── app.py
├── requirements.txt
├── README.md
└── diagrama_classes.puml
```

---

## Descrição dos arquivos

### app.py
Aplicação principal em Streamlit com toda a lógica de interface e dados.

### requirements.txt
Dependências necessárias:

```
streamlit
pandas
```

### README.md
Documentação do projeto.

### diagrama_classes.puml
Diagrama de classes simplificado (PlantUML).
