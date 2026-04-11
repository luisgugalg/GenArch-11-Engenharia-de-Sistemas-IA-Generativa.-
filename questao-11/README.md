📘 Questão 11 — Diagrama de Classes (POO)

## 🧠 1. Visão Geral

Este projeto apresenta a modelagem de um sistema utilizando **Diagrama de Classes UML**, com foco na aplicação de conceitos da **Programação Orientada a Objetos (POO)**.

O sistema representa entidades do mundo real como:

- Pessoa
- Cliente
- Funcionário
- Endereço
- Telefone
- Cargo
- Profissão

A modelagem foi construída com base nos princípios de:

- Herança
- Associação
- Generalização e Especialização
- Alta coesão
- Baixo acoplamento

---

## 🎯 2. Objetivo

Demonstrar, de forma prática, a aplicação dos conceitos fundamentais de POO:

- Reaproveitamento de código
- Redução de redundância
- Organização de classes
- Representação de relacionamentos entre entidades
- Uso correto de herança e associações

---

## 🏗️ 3. Estrutura do Sistema

A estrutura central do sistema é baseada na classe **Pessoa**, que atua como superclasse.

### Hierarquia:

Pessoa
├── Cliente
└── Funcionario


Outras entidades se relacionam com essas classes principais:

- Pessoa ↔ Endereco
- Pessoa ↔ Telefone
- Cliente ↔ Profissao
- Funcionario ↔ Cargo

---

## 📦 4. Classes do Sistema

### 👤 Pessoa (Superclasse)

Classe base que contém atributos comuns.

**Atributos:**
- nome: String
- dtNascimento: Date

---

### 🏠 Endereco

Representa os dados de localização.

**Atributos:**
- id: int
- logradouro: string
- bairro: string
- numero: string

---

### 📞 Telefone

Representa os telefones de uma pessoa.

**Atributos:**
- DDD: string
- DDI: string
- numero: string

📌 Observação: armazenado como string (não é usado para cálculo).

---

### 🛒 Cliente (Subclasse de Pessoa)

Representa clientes do sistema.

**Atributos:**
- codigo: int
- limiteCredito: float
- dtCompra: Date

---

### 👨‍💼 Funcionario (Subclasse de Pessoa)

Representa funcionários da organização.

**Atributos:**
- matricula: string
- salario: float
- dtAdmissao: Date

---

### 💼 Profissao

Representa a profissão do cliente.

**Atributos:**
- idProfissao: int
- nomeProfissao: string

---

### 🏢 Cargo

Representa o cargo do funcionário.

**Atributos:**
- idCargo: int
- descricaoCargo: string

---

## 🔗 5. Relacionamentos

### Pessoa ↔ Telefone
- Uma pessoa pode ter **um ou vários telefones**

---

### Pessoa ↔ Endereco
- Uma pessoa pode ter **um ou vários endereços**
- Um endereço pode estar associado a **várias pessoas**

---

### Cliente ↔ Profissao
- Um cliente possui uma profissão
- Uma profissão pode estar associada a vários clientes

---

### Funcionario ↔ Cargo
- Um funcionário possui **um cargo**
- Um cargo pode ter **vários funcionários**

---

## 📊 6. Cardinalidade

| Relacionamento        | Cardinalidade                |
|----------------------|-----------------------------|
| Pessoa ↔ Telefone    | 1 → 1..*                    |
| Pessoa ↔ Endereco    | 1..* ↔ 1..*                 |
| Funcionario ↔ Cargo  | 1 → 1 / 1 → N               |
| Cliente ↔ Profissao  | 1 → 1 / 1 → N               |

---

## 🧩 7. Conceitos de POO Aplicados

### ✔️ Herança
- Cliente e Funcionario herdam de Pessoa

### ✔️ Generalização
- Pessoa representa o conceito geral

### ✔️ Especialização
- Cliente e Funcionario possuem atributos específicos

### ✔️ Associação
- Classes se conectam por relações (ex: Pessoa → Telefone)

### ✔️ Alta Coesão
- Cada classe tem uma responsabilidade clara

### ✔️ Baixo Acoplamento
- Classes independentes facilitam manutenção

---

## ⚙️ 8. Regras de Negócio

- Toda pessoa possui nome e data de nascimento
- Cliente e funcionário são tipos de pessoa
- Uma pessoa pode ter múltiplos telefones
- Uma pessoa pode ter múltiplos endereços
- Um endereço pode ser compartilhado
- Funcionário deve ter um cargo
- Cargo pode ter vários funcionários
- Cliente pode ter uma profissão
- Telefones são armazenados como texto

---

## 💻 9. Exemplo de Implementação

python
class Pessoa:
    def __init__(self, nome, dt_nascimento):
        self.nome = nome
        self.dt_nascimento = dt_nascimento
        self.telefones = []
        self.enderecos = []


class Cliente(Pessoa):
    def __init__(self, nome, dt_nascimento, codigo, limite_credito):
        super().__init__(nome, dt_nascimento)
        self.codigo = codigo
        self.limite_credito = limite_credito


class Funcionario(Pessoa):
    def __init__(self, nome, dt_nascimento, matricula, salario):
        super().__init__(nome, dt_nascimento)
        self.matricula = matricula
        self.salario = salario



🚀 10. Vantagens da Modelagem
Reutilização de código
Facilidade de manutenção
Organização clara
Escalabilidade do sistema
Representação fiel do mundo real

🧾 11. Conclusão

A modelagem apresentada demonstra uma aplicação correta dos conceitos de POO, especialmente:

Herança
Organização de classes
Separação de responsabilidades

A classe Pessoa centraliza os dados comuns, enquanto Cliente e Funcionario especializam o comportamento do sistema.

Essa estrutura torna o sistema mais:

limpo
organizado
fácil de evoluir

📌 12. Resumo Final
Pessoa é a classe base
Cliente e Funcionario herdam de Pessoa
Pessoa possui telefones e endereços
Cliente se relaciona com profissão
Funcionário se relaciona com cargo
O sistema segue boas práticas de POO
