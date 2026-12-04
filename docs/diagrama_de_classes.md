# Diagrama de Classes — Sistema de Estacionamento

Tema 6 — Estacionamento. O diagrama corresponde ao código do pacote `model/`
(que não importa PySide6). A interface (`interface/`) apenas usa essas classes.

## 1. Diagrama de classes

![Diagrama de classes](img/diagrama_de_classes.png)

Legenda: `+` público, `-` privado (por convenção `_atributo`), `#` protegido;
texto *sublinhado* = membro de classe (estático); texto em *itálico* = abstrato;
`«property»` = atributo exposto por `@property`.

## 2. Classes de domínio

| Classe | Responsabilidade |
| --- | --- |
| `Estacionamento` | Coordena o pátio: guarda os andares, aloca vagas na entrada, encerra o ticket na saída e fornece as consultas (F4, F5, F6). |
| `Andar` | Agrupa as vagas de um andar e informa quais estão livres ou ocupadas. |
| `Vaga` | Uma vaga numerada de um andar; sabe se está livre e qual veículo a ocupa. Igualdade por (andar, número). |
| `Veiculo` (abstrata) | Dados do veículo (marca, modelo, ano, placa validada) e o contrato `calcular_tarifa`. |
| `Carro`, `Moto` | Subclasses concretas; cada uma calcula o valor com a sua `Tarifa`. |
| `Tarifa` (dataclass) | Objeto de valor com o valor da hora e o valor da fração de 15 min. |
| `Ticket` | Registro da permanência: veículo, vaga, entrada, saída e valor cobrado. |

## 3. Classe abstrata e polimorfismo

`Veiculo` é abstrata (`ABC` e `@abstractmethod`) e declara `calcular_tarifa(minutos)`.
`Carro` e `Moto` chamam `super().__init__()` no construtor e implementam o método com a
tarifa do seu tipo (`Carro.tarifa` e `Moto.tarifa`, configuráveis pelo F1 com
`definir_tarifa`). O `Ticket.encerrar()` chama `self._veiculo.calcular_tarifa(minutos)` sem
`if` ou `isinstance` por tipo: quem decide o valor é a subclasse do veículo.

## 4. Relacionamentos

| Relacionamento | Tipo | Multiplicidade | Justificativa |
| --- | --- | --- | --- |
| `Estacionamento` — `Andar` | Composição | 1 para 0..* | O estacionamento cria os andares em `adicionar_andar` e os mantém; um andar não existe fora dele. |
| `Andar` — `Vaga` | Composição | 1 para 1..* | O construtor de `Andar` cria suas vagas; uma vaga pertence a um único andar e não existe sem ele. |
| `Estacionamento` — `Ticket` | Composição | 1 para 0..* | O estacionamento emite os tickets (abertos e histórico) e os guarda; o ticket só faz sentido dentro dele. |
| `Vaga` — `Veiculo` | Agregação | 1 para 0..1 | A vaga guarda o veículo apenas enquanto ele está estacionado; o veículo existe independentemente da vaga. |
| `Ticket` — `Vaga` | Associação | * para 1 | O ticket referencia a vaga ocupada (uma vaga aparece em vários tickets ao longo do tempo). |
| `Ticket` — `Veiculo` | Associação | * para 1 | O ticket referencia o veículo da permanência. |
| `Carro`, `Moto` → `Veiculo` | Herança | — | Especializam o cálculo da tarifa. |
| `Veiculo` → `Tarifa` | Dependência | 1 | Cada tipo de veículo usa um objeto `Tarifa` (valor de classe) no cálculo da cobrança. |

## 5. Hierarquia de exceções

![Hierarquia de exceções](img/hierarquia_de_excecoes.png)

| Exceção | Onde é lançada |
| --- | --- |
| `EstacionamentoError` (base) | Regras de `Vaga` (ocupar vaga já ocupada, números inválidos), `Andar` (quantidade de vagas inválida) e `Ticket` (encerrar ticket já encerrado ou com saída anterior à entrada). |
| `EstacionamentoLotadoError` | `Estacionamento.registrar_entrada` quando não há vaga livre em nenhum andar. |
| `VeiculoEstacionadoError` | `Estacionamento.registrar_entrada` quando a placa já está no pátio. |
| `VeiculoNaoEncontradoError` | `Estacionamento.registrar_saida` quando a placa não está no pátio. |
| `PlacaInvalidaError` | `Veiculo.__init__` quando a placa não tem 7 caracteres alfanuméricos. |

Todas são tratadas na interface (`Formulario.executar`) com `QMessageBox`, sem encerrar a
aplicação. Em `Ticket.encerrar`, o `ValueError` do cálculo é traduzido para
`EstacionamentoError` com `raise ... from`.

## 6. Métodos especiais e dataclass

- `__str__` em `Veiculo`, `Vaga`, `Andar` e `Ticket` (usados na interface).
- `__eq__` e `__hash__` em `Vaga` (por andar e número) e em `Veiculo` (por placa).
- `@dataclass` em `Tarifa`, objeto de valor simples.

## 7. Código-fonte dos diagramas (Mermaid)

O Mermaid é renderizado diretamente pelo GitHub e serve de fonte editável dos diagramas acima.

### Classes

```mermaid
classDiagram
    direction TB

    class Estacionamento {
        -list~Andar~ _andares
        -dict~str, Ticket~ _tickets_abertos
        -list~Ticket~ _historico
        +tuple~Andar~ andares
        +adicionar_andar(quantidade_vagas int) Andar
        +registrar_entrada(veiculo Veiculo, entrada datetime) Ticket
        +registrar_saida(placa str, saida datetime) Ticket
        +veiculos_no_patio() list~Ticket~
        +movimentacao() list~Ticket~
        +vagas_por_andar() list~tuple~
        -_normalizar_placa(placa str) str
        -_buscar_vaga_livre() Vaga
    }

    class Andar {
        -int _numero
        -tuple~Vaga~ _vagas
        +int numero
        +tuple~Vaga~ vagas
        +list~Vaga~ vagas_livres
        +list~Vaga~ vagas_ocupadas
        +primeira_vaga_livre() Vaga
        +__str__() str
    }

    class Vaga {
        -int _numero
        -int _andar
        -Veiculo _veiculo
        +int numero
        +int andar
        +Veiculo veiculo
        +bool livre
        +ocupar(veiculo Veiculo) None
        +liberar() None
        +__eq__(outra object) bool
        +__hash__() int
        +__str__() str
    }

    class Ticket {
        -int _proximo_numero$
        -int _numero
        -Veiculo _veiculo
        -Vaga _vaga
        -datetime _entrada
        -datetime _saida
        -float _valor_cobrado
        +int numero
        +Veiculo veiculo
        +Vaga vaga
        +datetime entrada
        +datetime saida
        +float valor_cobrado
        +bool aberto
        +minutos_permanencia(ate datetime) int
        +encerrar(saida datetime) float
        +__str__() str
    }

    class Veiculo {
        <<abstract>>
        +Tarifa tarifa$
        -str _marca
        -str _modelo
        -int _ano
        -str _placa
        +str marca
        +str modelo
        +int ano
        +str placa
        +definir_tarifa(tarifa Tarifa)$ None
        +calcular_tarifa(minutos int)* float
        #_valor_por_permanencia(tarifa Tarifa, minutos int) float
        +__eq__(outro object) bool
        +__hash__() int
        +__str__() str
    }

    class Carro {
        +Tarifa tarifa$
        +calcular_tarifa(minutos int) float
    }

    class Moto {
        +Tarifa tarifa$
        +calcular_tarifa(minutos int) float
    }

    class Tarifa {
        <<dataclass>>
        +float preco_hora
        +float valor_fracao
    }

    Estacionamento "1" *-- "0..*" Andar : compõe
    Andar "1" *-- "1..*" Vaga : compõe
    Estacionamento "1" *-- "0..*" Ticket : emite e guarda
    Ticket "*" --> "1" Vaga : ocupa
    Ticket "*" --> "1" Veiculo : refere-se a
    Vaga "1" o-- "0..1" Veiculo : abriga
    Veiculo <|-- Carro
    Veiculo <|-- Moto
    Veiculo "1" ..> "1" Tarifa : usa na cobrança
```

### Exceções

```mermaid
classDiagram
    direction TB
    class Exception
    class EstacionamentoError
    class EstacionamentoLotadoError
    class VeiculoEstacionadoError
    class VeiculoNaoEncontradoError
    class PlacaInvalidaError
    Exception <|-- EstacionamentoError
    EstacionamentoError <|-- EstacionamentoLotadoError
    EstacionamentoError <|-- VeiculoEstacionadoError
    EstacionamentoError <|-- VeiculoNaoEncontradoError
    EstacionamentoError <|-- PlacaInvalidaError
```