from abc import ABC, abstractmethod
from tarifa import Tarifa

class Veiculo(ABC):
    def __init__(self, marca: str, modelo: str, ano: int) -> None:
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    @abstractmethod
    def calcular_tarifa(self, minutos: int) -> int:
        pass


class Carro(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, portas: int) -> None:
        super().__init__(marca, modelo, ano)
        self.portas = portas

    def calcular_tarifa(self, minutos: int) -> int:
        if minutos < 0:
            raise ValueError("O tempo de estacionamento não pode ser negativo.")
        
        tarifa = Tarifa(8, 2)

        if minutos <= 60:
            return tarifa.preco_hora

        fracoes = (minutos - 60 + 14) // 15

        return tarifa.valor_hora + (fracoes * tarifa.valor_fracao)
        

class Moto(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, cilindradas: int) -> None:
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas

    def calcular_tarifa(self, minutos: int) -> int:
        if minutos < 0:
            raise ValueError("O tempo de estacionamento não pode ser negativo.")

        tarifa = Tarifa(4, 1)

        if minutos <= 60:
            return tarifa.preco_hora

        fracoes = (minutos - 60 + 14) // 15

        return tarifa.valor_hora + (fracoes * tarifa.valor_fracao)