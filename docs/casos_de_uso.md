========================================================================================

- **Casos de Uso - Sistema de Estacionamento:**
- **Ator principal:** Operador.

=======================================================================================

## F1: Configuração:
- **Objetivo:** Definir andares, vagas e tarifas.

- **Fluxo principal:**
    1 - O operador informa a quantidade de andares.
    2 - O operador informa o número de vagas de cada andar.
    3 - O operador informa o valor da hora e da fração extra (15 min) para carro e para moto.
    4 - O sistema cria andares, vagas e tarifas.

- **Resultado:** Estacionamento pronto para uso.

=======================================================================================

## F2: Entrada:
- **Objetivo:** Registrar a entrada, alocar vaga e emitir ticket.

- **Fluxo principal:**
    1 - O operador informa a placa, tipo (carro ou moto) e hora de entrada.
    2 - O sistema valida a placa (7 caracteres alfanúmericos).
    3 - O sistema verifica se a placa já está no pátio.
    4 - O sistema busca uma vaga livre e a aloca.
    5 - O sistema emite o ticket (placa, andar, vaga, hora).

- **Fluxos alternativos (exceção):**
    - Placa inválida -> 'PlacaInvalidaError'.
    - Placa já está no pátio -> 'VeiculoJaEstacionadoError'.
    - Sem vaga livre -> 'EstacionamentoLotadoError' (entrada bloqueada).

=======================================================================================

## F3: Saída e cobrança:
- **Objetivo:** Registrar a saída, calcular o valor, exibir o recibo e liberar a vaga.

- **Fluxo principal:**
    1 - O operador informa placa e a hora de saída.
    2 - O sistema localiza o ticket do veículo.
    3 - O sistema calcula o tempo de permanência.
    4 - O sistema calcula o valor com calcular_tarifa(minutos) (Carro ou Moto).
    5 - O sistema exibe o recibo (placa, tempo, valor).
    6 - O sistema libera a vaga.

- **Fluxos alternativos (exceção):**
    - Placa fora do pátio -> VeiculoNaoEncontradoError.

=======================================================================================

## F4: Veículos no pátio:
- **Objetivo:** Listar os veículos presentes.

- **Fluxo principal:**
    1 - O operador solicita a listagem.
    2 - O sistema exibe placa, tipo, andar, vaga e hora de entrada de cada veículo.

- **Fluxos alternativos (exceção):**
    - Pátio vazio -> o sistema informa que não há veículos.

=======================================================================================

## F5: Movimentação:
- **Objetivo:** Listar as entradas e saídas registradas.

- **Fluxo principal:**
    1 - O operador solicita o histórico.
    2 - O sistema exibe as entradas e saídas, com o valor cobrado em cada saída.

- **Fluxos alternativos (exceção):**
    - Sem movimentação -> o sistema informa histórico vazio.

=======================================================================================

## F6: Vagas por andar:
- **Objetivo:** Exibir as vagas livres e ocupadas de cada andar.

- **Fluxo principal:**
    1 - O operador solicita a consulta.
    2 - O sistema exibe, por andar, as vagas livres e ocupadas.

=======================================================================================