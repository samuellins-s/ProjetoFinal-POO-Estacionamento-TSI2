from dataclasses import dataclass

@dataclass
class Tarifa:
    preco_hora: float
    valor_fracao: float
    