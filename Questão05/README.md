# 💰 Sistema de Gastos Diários

## 📌 Descrição
Sistema acadêmico para controle de gastos diários com análise mensal.

---

## 🧠 Conceito Central
Uso de *atributos derivados* para simplificar agregações:
- tipo + valor
- forma + valor
- mês derivado da data

---

## 🏗️ Estrutura
```text
/projeto
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Tecnologias
- Python
- Streamlit
- Pandas

---

## ▶️ Execução

### 1. Instale as dependências
```bash
pip install -r requirements.txt
```

### 2. Execute a aplicação
```bash
streamlit run app.py
```

## Observações
- Os dados são mantidos em memória usando `st.session_state`.
- Ao recarregar a aplicação, os registros podem ser perdidos.
