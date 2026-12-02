import unittest
from datetime import datetime, timedelta

from model.andar import Andar
from model.estacionamento import Estacionamento
from model.excecoes import (
    EstacionamentoError,
    EstacionamentoLotadoError,
    VeiculoEstacionadoError,
    VeiculoNaoEncontradoError,
)

from model.ticket import Ticket
from model.vaga import Vaga
from model.veiculos import Carro, Moto

Entrada = datetime(2026,12,9,8,0)

class TesteVagaEAndar(unittest.TestCase):

    def test_vaga_iguais_pelo_andar_e_numero(self) -> None:
        self.assertEqual(Vaga(1,2), Vaga(1,2))
        self.assertEqual(len({Vaga(1,2), Vaga(1, 2)}), 1)
