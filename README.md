# ProjetoFinal-POO-Estacionamento

<a href="https://github.com/user-attachments/files/35412562/Projeto.Final.Programacao.Orientada.a.Objetos.com.Python.e.PySide6.pdf">
  <img width="900" height="130" alt="ESTACIONAMENTO (1)" src="https://github.com/user-attachments/assets/4787a0c8-039c-485c-9e22-303cac4f6482" />
</a>

## Integrantes:

- Maria Isabelly Soares da Silva.
- Samuel de Macedo Lins.
- Ulisses Gabriel de Lima Pinheiro.

Disciplina: Programação Orientada a Objetos — TSI/IFRN
Tema escolhido: Estacionamento

## Descrição do projeto:

- O sistema tem como objetivo automatizar o controle de um estacionamento de vários andares, facilitando o gerenciamento das vagas, entradas e saídas de veículos. Também realiza o cálculo das tarifas de acordo com o tipo de veículo e tempo de permanência, atendendo às necessidades do operador do estacionamento.

## Requisitos:

- Python 3.10 ou superior
- Git
- Sistema operacional em que foi testado: <Windows 11>

## Instalação:

- 1. Clone o repositório:
git clone <https://github.com/samuellins-s/ProjetoFinal-POO-Estacionamento-TSI2.git

- 2. Crie e ative o ambiente virtual:
  Windows: python -m venv .venv
          .venv\Scripts\activate
  Linux/macOS: python3 -m venv .venv
          source .venv/bin/activate

- 3. Instale as dependências:
pip install -r requirements.txt

## Execução:

- python main.py

## Funcionalidades:

| ID | Funcionalidade | Situação (completa / parcial) |
| --- | --- | --- |
| F1 | ... | ... |

## Estrutura do projeto:

ProjetoFinal-POO-Estacionamento-TSI2/
├── data/
|     └── __init__.py
|     └── carga_inicial.py
|
├── docs/
|     └── casos_de_uso.md
|     └── diagrama_de_classes.md
|  
├── interface/
|       └── __init__.py
|       └── janela_principal.py
|
├── model/
|      └── __init__.py
|      └── andar.py
|      └── estacionamento.py
|      └── excecoes.py
|      └── tarifa.py
|      └── ticket.py
|      └── vaga.py
|      └── veiculos.p
|
├── tests/
|      └── __init__.py
|      └── test_estacionamento.py
|
├── .gitattributes
├── LICENSE
├── main.py
└── README.md

## Descrição sobre as pastas:

  - data: contém os dados e as configurações iniciais do sistema.
  - docs: reúne a documentação do projeto, incluindo casos de uso e diagrama de classes.
  - interface: contém a janela principal e elementos da interface gráfica.
  - model: reúne as classes, regras de negócio e exceções do estacionamento.
  - tests: contém os testes do sistema.
  - main.py: arquivo responsável por iniciar a aplicação.

## Documentação:

- Casos de uso: docs/casos_de_uso.md
- Diagrama de classes: docs/diagrama_de_classes.md

## Capturas de tela:

![Tela principal](docs/img/tela_principal.png)
(falta por imagem da interface)

## Decisões de modelagem:

- Foi utilizada a classe abstrata Veiculo, com as subclasses Carro e Moto, permitindo calcular tarifas de acordo com cada tipo de veículo.

- A composição foi utilizada entre Estacionamento e Andar, e entre Andar e Vaga, representando a estrutura física do estacionamento.

- A classe Ticket associa o veículo à vaga e registra os horários de entrada e saída, além do valor cobrado.

## Referências e uso de ferramentas:

- Material didático disponibilizado pelo professor da disciplina.
- Documentação oficial do Python.
- Visual Studio Code como ambiente de desenvolvimento.
- Git e GitHub para controle de versão e armazenamento do projeto.
- ChatGPT utilizado como ferramenta de apoio na organização da documentação e esclarecimento de dúvidas durante o desenvolvimento.

## Limitações conhecidas:

- Até o momento, não foram identificadas limitações nas funcionalidades principais do sistema.