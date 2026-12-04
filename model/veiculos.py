from __future__ import annotations

from abc import ABC, abstractmethod

from model.excecoes import PlacaInvalidaError
from model.tarifa import Tarifa

TAMANHO_PLACA = 7
MINUTOS_PRIMEIRA_HORA = 60
MINUTOS_POR_FRACAO = 15


class Veiculo(ABC):
    """Veículo que usa o estacionamento; cada tipo calcula a sua tarifa."""

    tarifa: Tarifa

    def __init__(self, marca: str, modelo: str, ano: int, placa: str) -> None:
        placa = placa.strip().upper()
        if not (
            len(placa) == TAMANHO_PLACA and placa.isascii() and placa.isalnum()
        ):
            raise PlacaInvalidaError(
                f"Placa inválida '{placa}': deve ter exatamente "
                f"{TAMANHO_PLACA} caracteres alfanuméricos."
            )
        self._marca: str = marca
        self._modelo: str = modelo
        self._ano: int = ano
        self._placa: str = placa

    @property
    def marca(self) -> str:
        return self._marca

    @property
    def modelo(self) -> str:
        return self._modelo

    @property
    def ano(self) -> int:
        return self._ano

    @property
    def placa(self) -> str:
        return self._placa

    @classmethod
    def definir_tarifa(cls, tarifa: Tarifa) -> None:
        """Define a tarifa usada por todos os veículos deste tipo (F1)."""
        cls.tarifa = tarifa

    @abstractmethod
    def calcular_tarifa(self, minutos: int) -> float:
        pass

    def _valor_por_permanencia(self, tarifa: Tarifa, minutos: int) -> float:
        """Valor da hora mais uma fração para cada 15 min (completos ou
        iniciados) além da primeira hora."""
        if minutos < 0:
            raise ValueError("O tempo de estacionamento não pode ser negativo.")
        if minutos <= MINUTOS_PRIMEIRA_HORA:
            return tarifa.preco_hora

        minutos_extras = minutos - MINUTOS_PRIMEIRA_HORA
        fracoes = minutos_extras // MINUTOS_POR_FRACAO
        if minutos_extras % MINUTOS_POR_FRACAO > 0:
            fracoes += 1
        return tarifa.preco_hora + fracoes * tarifa.valor_fracao

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Veiculo):
            return False
        return self._placa == outro.placa

    def __hash__(self) -> int:
        return hash(self._placa)

    def __str__(self) -> str:
        return f"{self._marca} {self._modelo} ({self._ano}) - Placa {self._placa}"


class Carro(Veiculo):
    tarifa: Tarifa = Tarifa(8.0, 2.0)

    def __init__(self, marca: str, modelo: str, ano: int, placa: str) -> None:
        super().__init__(marca, modelo, ano, placa)

    def calcular_tarifa(self, minutos: int) -> float:
        return self._valor_por_permanencia(Carro.tarifa, minutos)


class Moto(Veiculo):
    tarifa: Tarifa = Tarifa(4.0, 1.0)

    def __init__(self, marca: str, modelo: str, ano: int, placa: str) -> None:
        super().__init__(marca, modelo, ano, placa)

    def calcular_tarifa(self, minutos: int) -> float:
        return self._valor_por_permanencia(Moto.tarifa, minutos)