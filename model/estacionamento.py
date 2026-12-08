from __future__ import annotations

from datetime import datetime

from model.andar import Andar
from model.excecoes import (
    EstacionamentoLotadoError,
    VeiculoJaEstacionadoError,
    VeiculoNaoEncontradoError,
)
from model.ticket import Ticket
from model.vaga import Vaga
from model.veiculos import Veiculo


class Estacionamento:
    def __init__(self) -> None:
        self._andares: list[Andar] = []
        self._tickets_abertos: dict[str, Ticket] = {}
        self._historico: list[Ticket] = []

    @property
    def andares(self) -> tuple[Andar, ...]:
        return tuple(self._andares)

    def adicionar_andar(self, quantidade_vagas: int) -> Andar:
        """Cria um novo andar, numerado na sequência dos que já existem."""
        andar = Andar(len(self._andares) + 1, quantidade_vagas)
        self._andares.append(andar)
        return andar

    def _normalizar_placa(self, placa: str) -> str:
        return placa.strip().upper()

    def _buscar_vaga_livre(self) -> Vaga | None:
        for andar in self._andares:
            vaga = andar.primeira_vaga_livre()
            if vaga is not None:
                return vaga
        return None

    def registrar_entrada(
        self, veiculo: Veiculo, entrada: datetime | None = None
    ) -> Ticket:
        """Aloca a primeira vaga livre para o veículo e emite o ticket."""
        placa = self._normalizar_placa(veiculo.placa)
        if placa in self._tickets_abertos:
            raise VeiculoJaEstacionadoError(
                f"O veículo de placa {placa} já está no pátio."
            )
        vaga = self._buscar_vaga_livre()
        if vaga is None:
            raise EstacionamentoLotadoError(
                "Estacionamento lotado: não há vagas livres em nenhum andar."
            )
        if entrada is None:
            entrada = datetime.now()

        vaga.ocupar(veiculo)
        ticket = Ticket(veiculo, vaga, entrada)
        self._tickets_abertos[placa] = ticket
        self._historico.append(ticket)
        return ticket

    def registrar_saida(
        self, placa: str, saida: datetime | None = None
    ) -> Ticket:
        placa_normalizada = self._normalizar_placa(placa)
        if placa_normalizada not in self._tickets_abertos:
            raise VeiculoNaoEncontradoError(
                f"Nenhum veículo de placa {placa_normalizada} está no pátio."
            )
        if saida is None:
            saida = datetime.now()

        ticket = self._tickets_abertos[placa_normalizada]
        ticket.encerrar(saida)
        ticket.vaga.liberar()
        del self._tickets_abertos[placa_normalizada]
        return ticket

    def veiculos_no_patio(self) -> list[Ticket]:
        """Tickets em aberto, isto é, dos veículos que estão no pátio."""
        return list(self._tickets_abertos.values())

    def movimentacao(self) -> list[Ticket]:
        """Todos os tickets já emitidos, abertos e encerrados."""
        return list(self._historico)

    def vagas_por_andar(self) -> list[tuple[int, int, int]]:
        """Lista com (número do andar, livres, ocupadas) de cada andar."""
        resumo: list[tuple[int, int, int]] = []
        for andar in self._andares:
            resumo.append(
                (
                    andar.numero,
                    len(andar.vagas_livres),
                    len(andar.vagas_ocupadas),
                )
            )
        return resumo

    def resetar(self) -> None:
        """Apaga andares, veículos no pátio e histórico."""
        self._andares.clear()
        self._tickets_abertos.clear()
        self._historico.clear()