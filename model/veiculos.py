from abc import ABC, abstractmethod
from model.tarifa import Tarifa
from model.excecoes import PlacaInvalidaError

class Veiculo(ABC):
    def __init__(self, marca: str, modelo: str, ano: int, placa: str) -> None:

        if not (len(placa) == 7 and placa.isascii() and placa.isalnum()):
            raise PlacaInvalidaError(f"Placa inválida '{placa}': deve ter exatamente 7 caracteres alfanuméricos.")

        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        self.placa = placa

    @abstractmethod
    def calcular_tarifa(self, minutos: int) -> int:
        pass

    def __str__(self) -> str:
        return f'DESCRIÇÃO DO VEÍCULO:\nMarca {self.marca} ; Modelo: {self.modelo} ; Ano: {self.ano} ; Placa: {self.placa}'


class Carro(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, placa: str) -> None:
        super().__init__(marca, modelo, ano, placa)

    def calcular_tarifa(self, minutos: int) -> int:
        if minutos < 0:
            raise ValueError("O tempo de estacionamento não pode ser negativo.")
        
        tarifa = Tarifa(8, 2)

        if minutos <= 60:
            return tarifa.preco_hora

        fracoes = (minutos - 60 + 14) // 15

        return tarifa.preco_hora + (fracoes * tarifa.valor_fracao)

    def __str__(self) -> str:
        return super().__str__()


class Moto(Veiculo):
    def __init__(self, marca: str, modelo: str, ano: int, placa: str) -> None:
        super().__init__(marca, modelo, ano, placa)

    def calcular_tarifa(self, minutos: int) -> int:
        if minutos < 0:
            raise ValueError("O tempo de estacionamento não pode ser negativo.")

        tarifa = Tarifa(4, 1)

        if minutos <= 60:
            return tarifa.preco_hora

        fracoes = (minutos - 60 + 14) // 15

        return tarifa.preco_hora + (fracoes * tarifa.valor_fracao)

    def __str__(self) -> str:
        return super().__str__()
