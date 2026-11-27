from __future__ import annotations

from datetime import datetime

from model.excecoes import EstacionamentoError
from model.vaga import Vaga
from model.veiculos import Veiculo

SEGUNDOS_POR_MINUTO = 60

class Ticket:
    """Registro da permanência de um veículo em uma vaga."""

    _proximo_numero: int = 1

    def __init__(
        self, veiculo: Veiculo, vaga: Vaga, entrada: datetime
    ) -> None:
        self._numero: int = Ticket._proximo_numero
        Ticket._proximo_numero += 1
        self._veiculo: Veiculo = veiculo
        self._vaga: Vaga = vaga
        self._entrada: datetime = entrada
        self._saida: datetime | None = None
        self._valor_cobrado: float | None = None

    @property
    def numero(self) -> int:
        return self._numero

    @property
    def veiculo(self) -> Veiculo:
        return self._veiculo

    @property
    def vaga(self) -> Vaga:
        return self._vaga

    @property
    def entrada(self) -> datetime:
        return self._entrada

    @property
    def saida(self) -> datetime | None:
        return self._saida

    @property
    def valor_cobrado(self) -> float | None:
        return self._valor_cobrado

    @property
    def aberto(self) -> bool:
        return self._saida is None

    def minutos_permanencia(self, ate: datetime) -> int:
        if ate < self._entrada:
            raise ValueError(
                "A hora de saída não pode ser anterior à hora de entrada."
            )
        segundos = (ate - self._entrada).total_seconds()
        minutos = int(segundos // SEGUNDOS_POR_MINUTO)
        if segundos % SEGUNDOS_POR_MINUTO > 0:
            minutos += 1
        return minutos

    def encerrar(self, saida: datetime) -> float:
        if not self.aberto:
            raise EstacionamentoError(f"O {self} já foi encerrado.")
        try:
            minutos = self.minutos_permanencia(saida)
            valor = self._veiculo.calcular_tarifa(minutos)
        except ValueError as erro:
            raise EstacionamentoError(
                f"Não foi possível encerrar o ticket #{self._numero}: {erro}"
            ) from erro
        self._saida = saida
        self._valor_cobrado = valor
        return valor

    def __str__(self) -> str:
        return f"Ticket #{self._numero} - {self._veiculo.placa} - {self._vaga}"