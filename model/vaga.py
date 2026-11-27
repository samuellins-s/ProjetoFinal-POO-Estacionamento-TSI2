
from __future__ import annotations
 
from model.excecoes import EstacionamentoError
from model.veiculos import Veiculo
 
NUMERO_MINIMO = 1
 
 
class Vaga:
    """Uma vaga de um andar, que pode estar livre ou ocupada por um veículo."""
 
    def __init__(self, numero: int, andar: int) -> None:
        if numero < NUMERO_MINIMO:
            raise EstacionamentoError(
                f"O número da vaga deve ser maior ou igual a {NUMERO_MINIMO}."
            )
        if andar < NUMERO_MINIMO:
            raise EstacionamentoError(
                f"O número do andar deve ser maior ou igual a {NUMERO_MINIMO}."
            )
        self._numero: int = numero
        self._andar: int = andar
        self._veiculo: Veiculo | None = None
 
    @property
    def numero(self) -> int:
        return self._numero
 
    @property
    def andar(self) -> int:
        return self._andar
 
    @property
    def veiculo(self) -> Veiculo | None:
        return self._veiculo
 
    @property
    def livre(self) -> bool:
        return self._veiculo is None
 
    def ocupar(self, veiculo: Veiculo) -> None:
        """Coloca o veículo na vaga, se ela estiver livre."""
        if not self.livre:
            raise EstacionamentoError(
                f"A {self} já está ocupada pelo veículo {self._veiculo.placa}."
            )
        self._veiculo = veiculo
 
    def liberar(self) -> None:
        """Deixa a vaga livre novamente."""
        self._veiculo = None
 
    def __eq__(self, outra: object) -> bool:
        if type(outra) is not Vaga:
            return False
        return (self._andar, self._numero) == (outra.andar, outra.numero)
 
    def __hash__(self) -> int:
        return hash((self._andar, self._numero))
 
    def __str__(self) -> str:
        return f"Andar {self._andar} - Vaga {self._numero}"