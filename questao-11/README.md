README — Questão 11: Diagrama de Classes

1. Descrição da questão

Esta questão propõe a construção e a interpretação de um Diagrama de Classes UML para representar a estrutura de um sistema orientado a objetos.
O foco principal está em modelar corretamente:

as classes do domínio;
seus atributos;
os relacionamentos entre as entidades;
a herança entre classes;
as cardinalidades;
e a organização do sistema com alta coesão e baixo acoplamento.

A modelagem apresentada busca representar um cenário com pessoas, clientes, funcionários, endereços, telefones, cargos e profissões, evidenciando como essas entidades se conectam em um sistema real.

2. Objetivo da atividade

O objetivo desta questão é aplicar os conceitos de Programação Orientada a Objetos e modelagem UML, demonstrando:

identificação de classes e responsabilidades;
uso de generalização/especialização;
separação entre atributos comuns e atributos específicos;
definição de associações entre entidades;
interpretação de multiplicidade;
organização lógica do domínio do problema.

Além disso, a questão reforça boas práticas de modelagem, como evitar duplicação de dados e distribuir responsabilidades de forma clara.

3. Visão geral da modelagem

O diagrama apresenta a classe Pessoa como elemento central da modelagem.
A partir dela, surgem especializações e associações com outras entidades do sistema.

Estrutura principal do diagrama
Pessoa é a superclasse.
Cliente e Funcionário herdam de Pessoa.
Pessoa se relaciona com Telefone.
Pessoa se relaciona com Endereço.
Cliente se relaciona com Profissão.
Funcionário se relaciona com Cargo.

Essa organização permite reutilizar atributos comuns e especializar apenas o que for necessário em cada classe derivada.

4. Classes do diagrama
4.1 Classe Pessoa

A classe Pessoa é a superclasse da modelagem.
Ela representa os dados comuns que podem ser compartilhados por clientes e funcionários.

Atributos
nome: String
dtNascimento: Date
Papel no sistema

A função da classe Pessoa é centralizar as informações genéricas de qualquer pessoa cadastrada no sistema.
Em vez de repetir nome e data de nascimento em várias classes, esses atributos são definidos uma única vez.

Vantagem dessa abordagem
evita redundância;
facilita manutenção;
melhora a reutilização;
torna o modelo mais limpo e escalável.
4.2 Classe Endereco

A classe Endereco representa os dados de localização associados a uma pessoa.

Atributos
id: int
logradouro: string
bairro: string
numero: string
Papel no sistema

Ela armazena as informações de endereço sem misturá-las diretamente com a classe Pessoa.
Isso melhora a organização do modelo e separa responsabilidades.

4.3 Classe Telefone

A classe Telefone representa os números de telefone associados a uma pessoa.

Atributos
DDD: string
DDI: String
numero: String
Observação importante

Os dados foram definidos como string porque não serão utilizados para cálculos, mas apenas para armazenamento e exibição.
Essa é uma escolha correta, pois números de telefone podem conter:

zeros à esquerda;
símbolos;
códigos internacionais;
formatações específicas.
4.4 Classe Cliente

A classe Cliente é uma subclasse de Pessoa.

Atributos
codigo: int
limiteCredito: float
dtCompra: Date
Papel no sistema

Representa as pessoas que possuem vínculo comercial com o sistema, ou seja, que realizam compras e possuem informações específicas de cliente.

Herança

Como Cliente herda de Pessoa, ele também possui:

nome
dtNascimento

Esses atributos não precisam ser repetidos na própria classe Cliente.

4.5 Classe Funcionario

A classe Funcionario também é uma subclasse de Pessoa.

Atributos
matricula: String
salario: Float
dtAdmissao: Date
Papel no sistema

Representa os colaboradores da organização, armazenando dados próprios da relação de trabalho.

Herança

Assim como Cliente, o Funcionario herda automaticamente de Pessoa:

nome
dtNascimento
4.6 Classe Profissao

A classe Profissao descreve a profissão vinculada ao cliente.

Atributos
idProfissao: int
nomeProfissao: string
Papel no sistema

Serve para categorizar ou identificar a ocupação profissional do cliente.

4.7 Classe Cargo

A classe Cargo representa a função ocupada por um funcionário dentro da organização.

Atributos
idCargo: int
descricaoCargo: string
Papel no sistema

Permite estruturar melhor a hierarquia e os dados funcionais do colaborador.

5. Relacionamentos do diagrama
5.1 Relacionamento entre Pessoa e Endereco

O diagrama indica uma associação entre Pessoa e Endereco.

Interpretação

O texto anotado informa que:

um endereço pode estar associado a várias pessoas;
uma pessoa pode estar associada a um ou vários endereços.
Leitura prática

Esse relacionamento pode ser entendido como uma associação de múltiplos para múltiplos, dependendo da regra de negócio adotada.

Exemplo
duas pessoas podem morar no mesmo endereço;
uma pessoa pode possuir mais de um endereço, como residencial e comercial.
Regra importante

Esse tipo de modelagem é útil em cenários reais, pois evita duplicação desnecessária de endereços.

5.2 Relacionamento entre Pessoa e Telefone

O diagrama informa que:

a pessoa pode ter um ou vários números de telefone.
Interpretação

Uma única pessoa pode possuir:

telefone residencial;
celular pessoal;
telefone comercial;
telefone de contato alternativo.
Cardinalidade esperada
uma pessoa → 1..* telefones

Isso indica que o sistema deve permitir mais de um telefone por pessoa.

5.3 Herança entre Pessoa, Cliente e Funcionario

Esse é um dos pontos centrais da questão.

Interpretação

Cliente e Funcionario são especializações de Pessoa.

Significado

Toda instância de Cliente é também uma Pessoa.
Toda instância de Funcionario é também uma Pessoa.

Vantagens
reaproveitamento de atributos comuns;
redução de duplicidade;
melhor organização semântica;
facilidade de expansão futura.
Exemplo

Se futuramente o sistema precisar incluir outra entidade, como Fornecedor, ela também poderia herdar de Pessoa, caso compartilhe os mesmos dados básicos.

5.4 Relacionamento entre Cliente e Profissao

O diagrama conecta Cliente à classe Profissao.

Interpretação

Esse relacionamento indica que o cliente está vinculado a uma profissão.

Possível leitura de negócio
um cliente pode ter uma profissão;
uma mesma profissão pode estar associada a vários clientes.
Exemplo

Diversos clientes podem possuir a profissão “Professor”, “Engenheiro” ou “Administrador”.

5.5 Relacionamento entre Funcionario e Cargo

O diagrama informa que:

o funcionário está associado a um cargo;
o cargo pode ter um ou vários funcionários.
Interpretação

Cada funcionário ocupa um cargo específico, enquanto um cargo pode ser compartilhado por vários funcionários.

Exemplo

O cargo “Atendente” pode estar associado a muitos funcionários.

Cardinalidade
funcionário → 1 cargo
cargo → 1..* funcionários
6. Cardinalidades identificadas

As cardinalidades representam a quantidade de instâncias que podem participar de um relacionamento.

Resumo das cardinalidades presentes no diagrama

Pessoa ↔ Telefone

uma pessoa pode ter um ou vários telefones

Funcionario ↔ Cargo

um funcionário possui um cargo
um cargo pode ter um ou vários funcionários

Pessoa ↔ Endereco

um endereço pode estar associado a várias pessoas
uma pessoa pode estar associada a um ou vários endereços

Cliente ↔ Profissao

o cliente se associa a uma profissão, e uma profissão pode atender vários clientes, conforme a leitura mais coerente do modelo
7. Aplicação dos conceitos de POO

Esta questão trabalha diretamente os seguintes conceitos:

7.1 Herança

A herança aparece quando Cliente e Funcionario reaproveitam atributos da classe Pessoa.

7.2 Generalização

Pessoa representa a generalização dos elementos que têm características em comum.

7.3 Especialização

Cliente e Funcionario são especializações, pois acrescentam características próprias.

7.4 Associação

As classes se conectam por meio de relacionamentos que representam vínculos do domínio real.

7.5 Coesão

Cada classe possui uma responsabilidade bem definida.

7.6 Baixo acoplamento

Separar telefone, endereço, cargo e profissão em classes próprias torna o sistema mais modular e mais fácil de evoluir.

8. Justificativa da modelagem

A anotação do diagrama destaca que a transformação de classes e responsabilidades ajuda a alcançar:

alta coesão;
baixo acoplamento;
melhor manutenção;
melhor escalabilidade;
divisão mais clara de responsabilidades.

Isso significa que o sistema passa a crescer de forma mais organizada, porque cada parte tem sua função própria.

Exemplo dessa melhoria

Em vez de colocar telefone, endereço, profissão e cargo todos dentro de uma única classe grande e confusa, o modelo distribui essas informações em entidades próprias.

Resultado:

maior clareza;
menos repetição;
maior facilidade para alteração futura;
estrutura mais próxima do mundo real.
9. Regras de negócio implícitas no diagrama

Com base na modelagem, é possível identificar as seguintes regras de negócio:

Toda pessoa deve possuir dados básicos, como nome e data de nascimento.
Cliente e funcionário são tipos específicos de pessoa.
Uma pessoa pode possuir múltiplos telefones.
Um endereço pode ser compartilhado por várias pessoas.
Uma pessoa pode ter um ou mais endereços.
Um funcionário obrigatoriamente está vinculado a um cargo.
Um cargo pode ser ocupado por vários funcionários.
Um cliente pode estar relacionado a uma profissão.
Telefone deve ser armazenado como texto, e não como número inteiro.
A modelagem foi construída pensando em reutilização e expansão do sistema.
10. Possível implementação em código orientado a objetos

A seguir está uma interpretação simplificada de como essa modelagem poderia ser levada para código:

class Pessoa:
    def __init__(self, nome, dt_nascimento):
        self.nome = nome
        self.dt_nascimento = dt_nascimento
        self.telefones = []
        self.enderecos = []


class Cliente(Pessoa):
    def __init__(self, nome, dt_nascimento, codigo, limite_credito, dt_compra, profissao):
        super().__init__(nome, dt_nascimento)
        self.codigo = codigo
        self.limite_credito = limite_credito
        self.dt_compra = dt_compra
        self.profissao = profissao


class Funcionario(Pessoa):
    def __init__(self, nome, dt_nascimento, matricula, salario, dt_admissao, cargo):
        super().__init__(nome, dt_nascimento)
        self.matricula = matricula
        self.salario = salario
        self.dt_admissao = dt_admissao
        self.cargo = cargo


class Telefone:
    def __init__(self, ddi, ddd, numero):
        self.ddi = ddi
        self.ddd = ddd
        self.numero = numero


class Endereco:
    def __init__(self, id_endereco, logradouro, bairro, numero):
        self.id = id_endereco
        self.logradouro = logradouro
        self.bairro = bairro
        self.numero = numero


class Profissao:
    def __init__(self, id_profissao, nome_profissao):
        self.id_profissao = id_profissao
        self.nome_profissao = nome_profissao


class Cargo:
    def __init__(self, id_cargo, descricao_cargo):
        self.id_cargo = id_cargo
        self.descricao_cargo = descricao_cargo
11. Análise técnica da modelagem

A modelagem está correta do ponto de vista conceitual porque:

separa bem os elementos do domínio;
aplica herança de forma apropriada;
usa entidades específicas para dados independentes;
representa o mundo real com boa fidelidade;
permite evolução futura do sistema.
Pontos fortes
boa reutilização por meio de Pessoa;
classes específicas para evitar sobrecarga de responsabilidades;
relacionamentos coerentes;
organização adequada para implementação em banco de dados e em código.
Possível melhoria

Ao passar esse diagrama para implementação real, pode ser necessário definir com mais precisão:

se Pessoa e Endereco será de fato muitos-para-muitos;
se Cliente terá exatamente uma profissão ou várias;
se telefone será obrigatório ou opcional.

Esses detalhes dependem da regra de negócio final.

12. Conclusão

A Questão 11 demonstra uma modelagem orientada a objetos bem estruturada, com uso correto de:

herança;
associações;
cardinalidade;
separação de responsabilidades.

A classe Pessoa funciona como núcleo do modelo, enquanto Cliente e Funcionario representam especializações naturais.
As classes auxiliares Endereco, Telefone, Profissao e Cargo enriquecem o domínio e tornam a estrutura mais próxima de uma aplicação real.

Trata-se de uma solução que favorece:

manutenção;
clareza;
escalabilidade;
reaproveitamento de código;
fidelidade ao paradigma orientado a objetos.
13. Resumo final

Este diagrama modela um sistema em que:

Pessoa é a classe principal;
Cliente e Funcionario herdam de Pessoa;
Pessoa pode ter múltiplos telefones;
Pessoa pode estar ligada a um ou mais endereços;
Cliente se relaciona com Profissao;
Funcionario se relaciona com Cargo;
o sistema foi estruturado com foco em organização, manutenção e crescimento.
