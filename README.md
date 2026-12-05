# POO: ProjetoFinal - Estacionamento:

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
| F1 | Configuração (andares, vagas e tarifas de carro e moto) | completa |
| F2 | Entrada (registro do veículo, alocação de vaga e ticket) | completa |
| F3 | Saída e Cobrança (tempo, valor, recibo e liberação da vaga) | completa |
| F4 | Veículos no pátio (placa, tipo, andar, vaga e hora de entrada) | completa |
| F5 | Movimentação (entradas e saídas com o valor cobrado) | completa |
| F4 | Vagas por Andar (livres e ocupadas de cada andar) | completa |

## Estrutura do projeto:

```
ProjetoFinal-POO-Estacionamento-TSI2/
├── data/
|     └── __init__.py
|     └── carga_inicial.py
|
├── docs/
|     └── casos_de_uso.md
|     └── diagrama_de_classes.md
|     └── img/
|           └── 1_janela_principal.png
|           └── 2_configuracao.png
|           └── 3_entrada.png
|           └── 4_saidaecobranca.png
|           └── 5_veiculosnopatio.png
|           └── 6_movimentacao.png
|           └── 7_vagasporandar.png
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
|      └── veiculos.py
|
├── tests/
|      └── __init__.py
|      └── test_estacionamento.py
|
├── .gitattributes
├── LICENSE
├── main.py
└── README.md
```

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

## Janela Principal:
![Janela Principal](docs/img/1_janela_principal.png)

## F1 - Configuração:
![Configuração](docs/img/2_configuracao.png)

## F2 - Entrada:
![Entrada](docs/img/3_entrada.png)

## F3 - Saída e Cobrança:
![Saída e Cobrança](docs/img/4_saidaecobranca.png)

## F4 - Veículos no Pátio:
![Veículos no Pátio](docs/img/5_veiculosnopatio.png)

## F5 - Movimentação:
![Movimentação](docs/img/6_movimentacao.png)

## F6 - Vagas Por Andar:
![Vagas Por Andar](docs/img/7_vagasporandar.png)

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