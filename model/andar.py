from __future__ import annotations
 
from model.excecoes import EstacionamentoError
from model.vaga import NUMERO_MINIMO, Vaga
 
 
class Andar:
 
    def __init__(self, numero: int, quantidade_vagas: int) -> None:
        if numero < NUMERO_MINIMO:
            raise EstacionamentoError(
                f"O número do andar deve ser maior ou igual a {NUMERO_MINIMO}."
            )
        if quantidade_vagas <= 0:
            raise EstacionamentoError(
                "A quantidade de vagas do andar deve ser maior que zero."
            )
        self._numero: int = numero
 
        vagas: list[Vaga] = []
        for numero_vaga in range(NUMERO_MINIMO, quantidade_vagas + 1):
            vagas.append(Vaga(numero_vaga, numero))
        self._vagas: tuple[Vaga, ...] = tuple(vagas)
 
    @property
    def numero(self) -> int:
        return self._numero
 
    @property
    def vagas(self) -> tuple[Vaga, ...]:
        return self._vagas
 
    @property
    def vagas_livres(self) -> list[Vaga]:
        livres: list[Vaga] = []
        for vaga in self._vagas:
            if vaga.livre:
                livres.append(vaga)
        return livres
 
    @property
    def vagas_ocupadas(self) -> list[Vaga]:
        ocupadas: list[Vaga] = []
        for vaga in self._vagas:
            if not vaga.livre:
                ocupadas.append(vaga)
        return ocupadas
 
    def primeira_vaga_livre(self) -> Vaga | None:
        for vaga in self._vagas:
            if vaga.livre:
                return vaga
        return None
 
    def __str__(self) -> str:
        return (
            f"Andar {self._numero} - "
            f"{len(self.vagas_livres)}/{len(self._vagas)} vagas livres"
        )