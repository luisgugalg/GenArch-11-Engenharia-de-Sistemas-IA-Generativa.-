# Questão 11 — Herança com Streamlit e Python

## 1. Visão geral do projeto

Este projeto apresenta uma aplicação acadêmica desenvolvida em **Python com Streamlit**, com foco na demonstração do conceito de **Herança** na **Programação Orientada a Objetos (POO)**.

A proposta central consiste em refatorar uma modelagem anterior, na qual as entidades **Cliente** e **Funcionário** estavam estruturadas de modo redundante, para um novo modelo orientado a **generalização e especialização**.

Nesse novo desenho:

- a classe **Pessoa** atua como **superclasse**;
- as classes **Cliente** e **Funcionario** atuam como **subclasses**;
- os atributos comuns são centralizados na superclasse;
- os atributos específicos permanecem em cada subclasse;
- a interface em Streamlit permite cadastrar, listar e separar visualmente os registros por tipo.

---

## 2. Objetivo acadêmico

O objetivo desta questão é comprovar, de forma prática, a aplicação dos seguintes conceitos:

- **Herança**
- **Generalização**
- **Especialização**
- **Reaproveitamento de código**
- **Redução de redundância**
- **Organização orientada a objetos**
- **Integração entre backend em Python e interface interativa em Streamlit**

A solução também evidencia como a herança melhora a legibilidade e a manutenção do código, principalmente quando há múltiplas entidades que compartilham atributos em comum.

---

## 3. Estrutura conceitual da modelagem

### 3.1 Superclasse

A classe base do sistema é:

```python
class Pessoa
```

Ela representa a abstração geral de um usuário do sistema.

#### Atributos comuns da superclasse `Pessoa`

- `nome`
- `cpf`
- `email`
- `telefone`

Esses atributos foram concentrados em um único ponto da aplicação para evitar duplicação entre cliente e funcionário.

---

### 3.2 Subclasses

As subclasses especializadas são:

```python
class Cliente(Pessoa)
class Funcionario(Pessoa)
```

#### Classe `Cliente`

A classe `Cliente` herda todos os atributos da classe `Pessoa` e adiciona:

- `codigo_cliente`
- `endereco`
- `limite_credito`

#### Classe `Funcionario`

A classe `Funcionario` herda todos os atributos da classe `Pessoa` e adiciona:

- `matricula`
- `cargo`
- `salario`

---

## 4. Como a herança foi aplicada no código

A herança foi aplicada utilizando a sintaxe de subclasses do Python:

```python
class Cliente(Pessoa):
```

e

```python
class Funcionario(Pessoa):
```

Além disso, o reaproveitamento dos atributos gerais foi realizado através do uso de `super()` dentro do método construtor `__init__`.

### Exemplo conceitual

```python
super().__init__(nome, cpf, email, telefone)
```

Com isso:

- a superclasse inicializa os dados comuns;
- a subclasse complementa a construção do objeto com seus próprios atributos;
- o código fica mais organizado e menos repetitivo.

---

## 5. Benefícios da refatoração

A refatoração proposta traz os seguintes ganhos:

### 5.1 Eliminação de redundância

Sem herança, os mesmos atributos gerais precisariam ser declarados e manipulados separadamente em `Cliente` e `Funcionario`.

Com a criação da superclasse `Pessoa`, os atributos comuns passam a existir em um único local.

### 5.2 Melhor organização da modelagem

A solução deixa explícita a relação entre as entidades:

- **Pessoa** é o conceito genérico;
- **Cliente** e **Funcionario** são especializações desse conceito.

### 5.3 Facilidade de manutenção

Caso seja necessário alterar a estrutura comum da aplicação, a mudança é feita apenas na superclasse.

### 5.4 Clareza didática

A aplicação demonstra visualmente, na interface, que existe uma base comum e partes específicas para cada tipo de usuário.

---

## 6. Organização funcional da aplicação

A aplicação foi construída em um único arquivo `app.py`, conforme solicitado, com separação lógica por:

- classes de domínio;
- funções de apoio;
- funções de interface;
- controle de estado com `st.session_state`.

---

## 7. Funcionalidades implementadas

### 7.1 Cadastro de usuários

Na aba **Cadastro**, o usuário escolhe o tipo de registro:

- `Cliente`
- `Funcionário`

Após essa escolha, a interface apresenta:

#### Dados gerais

- Nome
- CPF
- E-mail
- Telefone

#### Dados específicos do Cliente

- Código do Cliente
- Endereço
- Limite de Crédito

#### Dados específicos do Funcionário

- Matrícula
- Cargo
- Salário

A renderização dinâmica dos campos específicos comprova a separação entre a parte herdada e a parte especializada da modelagem.

---

### 7.2 Lista geral de instâncias

A aba **Lista Geral** exibe todos os objetos cadastrados em uma coleção unificada.

Essa coleção representa um ponto importante da herança, pois armazena instâncias de subclasses diferentes sob uma visão geral comum.

Nessa tela, também há:

- métrica total de registros;
- total de clientes;
- total de funcionários;
- filtro por tipo.

---

### 7.3 Subpainel de clientes

A aba **Clientes** mostra apenas os objetos pertencentes à classe `Cliente`.

Nela é possível:

- visualizar registros específicos de clientes;
- realizar busca por nome;
- observar os dados herdados e os dados próprios da subclasse.

---

### 7.4 Subpainel de funcionários

A aba **Funcionários** mostra apenas os objetos pertencentes à classe `Funcionario`.

Nela é possível:

- visualizar registros específicos de funcionários;
- realizar busca por nome;
- observar a separação entre dados gerais e dados especializados.

---

### 7.5 Relatório unificado

A aba **Relatório** consolida as informações cadastradas e apresenta uma visão unificada dos objetos.

Esse relatório demonstra que:

- todos os registros compartilham uma base comum;
- cada subclasse acrescenta seus próprios dados;
- a herança permite unificação com flexibilidade.

---

## 8. Estrutura lógica do código

A implementação foi dividida nos seguintes blocos:

### 8.1 Classes do domínio

- `Pessoa`
- `Cliente`
- `Funcionario`

### 8.2 Inicialização do estado

Função responsável por criar as listas em memória:

- `lista_geral`
- `clientes`
- `funcionarios`

### 8.3 Funções de validação

Foram criadas rotinas para:

- validar campos obrigatórios;
- evitar CPF duplicado;
- verificar consistência mínima dos dados.

### 8.4 Funções de cadastro

As funções:

- `cadastrar_cliente()`
- `cadastrar_funcionario()`

instanciam os objetos das subclasses e os inserem nas listas apropriadas.

### 8.5 Funções de tela

As telas foram separadas por responsabilidade:

- `tela_cadastro()`
- `tela_lista_geral()`
- `tela_clientes()`
- `tela_funcionarios()`
- `tela_relatorio()`

---

## 9. Uso do `session_state`

O armazenamento dos dados foi feito com `st.session_state`, conforme a restrição do enunciado.

Isso significa que:

- os dados permanecem durante a interação da sessão;
- não há uso de banco de dados;
- não há persistência em disco;
- a aplicação trabalha em memória, de forma simples e compatível com a proposta acadêmica.

### Estruturas utilizadas

```python
st.session_state.lista_geral
st.session_state.clientes
st.session_state.funcionarios
```

---

## 10. Como executar o projeto

### 10.1 Requisitos

- Python 3.10 ou superior
- Streamlit instalado

### 10.2 Instalação da dependência

```bash
pip install -r requirements.txt
```

### 10.3 Execução

No terminal, dentro da pasta do projeto, execute:

```bash
streamlit run app.py
```

---

## 11. Estrutura do projeto

```bash
projeto-heranca/
├── app.py
├── README.md
└── requirements.txt
```

---

## 12. Exemplo de `requirements.txt`

```txt
streamlit
```

---

## 13. Demonstração do conceito de generalização

A **generalização** ocorre quando se identifica que duas ou mais classes possuem características em comum e essas características passam a ser abstraídas em uma classe mais geral.

Neste projeto:

- `Cliente` e `Funcionario` possuíam campos repetidos;
- esses campos foram movidos para a classe `Pessoa`;
- isso representa formalmente a generalização do modelo.

Em termos práticos, a generalização foi evidenciada no código ao centralizar os seguintes dados na superclasse:

- nome
- cpf
- email
- telefone

---

## 14. Demonstração do conceito de especialização

A **especialização** ocorre quando cada subclasse herda a estrutura comum da superclasse e mantém apenas suas particularidades.

Neste projeto:

### `Cliente` especializa `Pessoa` com:

- código do cliente;
- endereço;
- limite de crédito.

### `Funcionario` especializa `Pessoa` com:

- matrícula;
- cargo;
- salário.

Assim, a aplicação mostra com clareza o equilíbrio entre:

- reaproveitamento da base comum;
- distinção entre os perfis específicos.

---

## 15. Justificativa técnica da solução

A solução foi planejada para atender ao contexto acadêmico solicitado, priorizando:

- clareza didática;
- simplicidade de execução;
- organização de código;
- uso direto de herança;
- compatibilidade com Streamlit;
- ausência de complexidades desnecessárias como banco de dados, APIs REST ou ORMs.

---

## 16. Pontos de qualidade observados

A implementação contempla os seguintes pontos positivos:

- uso correto de superclasse e subclasses;
- uso de `super()` para reaproveitamento do construtor;
- separação entre dados gerais e específicos;
- interface organizada por abas;
- uso de formulários com `st.form`;
- renderização condicional de campos conforme o tipo selecionado;
- armazenamento em memória com `session_state`;
- listagens separadas e relatório consolidado;
- código legível e adequado ao contexto universitário.

---

## 17. Possíveis extensões futuras

Embora a proposta atual seja intencionalmente simples, o projeto poderia evoluir futuramente para incluir:

- edição de registros;
- exclusão de registros;
- exportação de relatórios;
- persistência em arquivo ou banco de dados;
- autenticação;
- filtros avançados.

Essas melhorias, porém, não são necessárias para a entrega desta questão.

---

## 18. Conclusão

Esta solução demonstra, de forma prática e visual, a aplicação do conceito de **Herança** em Python com apoio do Streamlit.

A criação da superclasse `Pessoa` permitiu:

- remover duplicação de atributos;
- organizar melhor o domínio;
- evidenciar os conceitos de generalização e especialização;
- construir uma interface limpa e objetiva para cadastro e listagem.

Desse modo, o projeto atende ao propósito acadêmico da atividade ao unir:

- modelagem orientada a objetos;
- refatoração conceitual;
- implementação funcional;
- apresentação visual interativa.
