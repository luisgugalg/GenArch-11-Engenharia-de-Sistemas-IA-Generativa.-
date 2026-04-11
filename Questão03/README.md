# 🧍 Boneco em Movimento

## 📌 Descrição
Aplicação acadêmica baseada em orientação a objetos para simular o movimento de um boneco em um plano cartesiano (X, Y), controlado por direções cardinais via interface Streamlit.

---

## 🧠 Modelagem OO

A estrutura do sistema foi projetada com base em:

- Classe `Boneco`
- Enumeração `Direcao`

### Atributos
- Nome
- Posição X
- Posição Y
- Direção atual

### Comportamentos
- Movimentação em quatro direções
- Atualização de estado posicional

---

## 📁 Estrutura do Projeto
```text
/app/
├── app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Tecnologias
- Python
- Streamlit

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

---

## Observações
- A movimentação é controlada por botões.
- O estado do boneco é mantido em memória usando `st.session_state`.
- O método construtor foi ajustado para `__init__` para permitir a execução correta da aplicação.
