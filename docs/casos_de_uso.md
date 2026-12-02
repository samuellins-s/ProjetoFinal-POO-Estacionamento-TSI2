# Casos de Uso - Sistema de Estacionamento:

## Ator
- **Operador**: funcionário que usa o sistema.

================================================

## Caso de Uso 1 - Configurar estacionamento (F1):
- **Ator:** Operador.
- **Pré-condição:** Sistema iniciado.

- **Fluxo principal:**
    1 - Operador informa os andares e o número de vagas de cada um.
    2 - Operador informa o valor da hora e o valor da fração (15 min) para carro e para moto.
    3 - Sistema salva a configuração.

- **Pós-condição:** estacionamento configurado e pronto para uso.

================================================

## Caso de Uso 2 - Registrar entrada (F2):
- **Ator:** Operador.
- **Pré-condição:** sistema configurado.

- **Fluxo principal:**
    1 - Operador informa a placa e tipo do veículo (carro ou moto).
    2 - Sistema valida a placa (7 caracteres alfanúmericos).
    3 - Sistema aloca uma vaga livre e registra a hora de entrada do veículo.
    4 - Sistema emite o ticket.

- **Fluxos alternativos:**
    - Placa inválida -> 'PlacaInvalidaError'.
    - Placa já está no pátio -> 'VeiculoJaEstacionadoError'.
    - Sem vaga livre -> 'EstacionamentoLotadoError' (entrada bloqueada).
