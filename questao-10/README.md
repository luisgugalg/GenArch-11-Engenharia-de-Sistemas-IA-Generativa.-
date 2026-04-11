 

# Sistema de Controle de Salas de Reunião

## Objetivo

Esta aplicação foi desenvolvida em *Python* com *Streamlit* para controlar o uso de salas de reunião de uma empresa.

O sistema foi pensado com base na situação em que *Patrícia* precisa administrar o uso de três salas de reunião, realizando o cadastro de funcionários, o cadastro de salas, o agendamento de reuniões, a realocação de reuniões e a consulta de salas disponíveis em uma determinada data e faixa de horário.

O objetivo principal é facilitar a organização das reuniões, evitar conflitos de uso das salas e permitir uma gestão simples e eficiente do ambiente corporativo.

---

## Funcionalidades

A aplicação oferece as seguintes funcionalidades:

### 1. Cadastro de funcionários
Permite cadastrar funcionários com os seguintes dados:
- nome
- cargo
- ramal

Esses funcionários podem ser associados como responsáveis pelas reuniões agendadas.

### 2. Cadastro de salas
Permite cadastrar salas com:
- número ou nome da sala
- quantidade de lugares

Essas informações ajudam a organizar os espaços disponíveis para reunião.

### 3. Agendamento de reuniões
Permite registrar reuniões informando:
- assunto
- data
- horário de início
- horário de fim
- funcionário responsável
- sala

Durante o agendamento, o sistema valida se já existe outra reunião na mesma sala e no mesmo intervalo de tempo.

### 4. Listagem de reuniões agendadas
Exibe todas as reuniões registradas no sistema, organizadas por:
- data
- horário
- sala
- responsável
- assunto

### 5. Edição de reuniões
Permite alterar os dados de uma reunião já cadastrada, como:
- assunto
- data
- horário
- responsável
- sala

Ao editar, o sistema também verifica conflitos de horário.

### 6. Exclusão de reuniões
Permite remover uma reunião do sistema.

### 7. Realocação de reuniões
Permite mudar:
- sala
- data
- horário de início
- horário de fim

Essa funcionalidade é útil quando uma reunião precisa ser transferida para outro local ou outro período.

### 8. Consulta de salas livres
Permite consultar quais salas estão disponíveis em:
- uma data específica
- uma faixa de horário específica

Essa funcionalidade ajuda na escolha da sala ideal antes de realizar um novo agendamento.

---

## Tecnologias Utilizadas

Este projeto foi desenvolvido com as seguintes tecnologias:

- *Python 3*
- *Streamlit*
- *Dataclasses*
- *Typing*
- *Programação Orientada a Objetos (POO)*

---

## Estrutura do Projeto

A estrutura básica do projeto pode ser organizada da seguinte forma:

```bash
projeto-salas-reuniao/
│
├── app.py
├── README.md
└── requirements.txt