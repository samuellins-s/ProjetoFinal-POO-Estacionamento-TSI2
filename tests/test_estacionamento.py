import unittest
from datetime import datetime, timedelta

from model.andar import Andar
from model.estacionamento import Estacionamento
from model.excecoes import (
    EstacionamentoError,
    EstacionamentoLotadoError,
    VeiculoJaEstacionadoError,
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

    def test_vaga_com_numero_invalido(self) -> None:
        with self.assertRaises(EstacionamentoError):
            Vaga(0, 1)

    def test_ocupar_vaga_ja_ocupada(self) -> None:
        vaga = Vaga(1, 1)
        vaga.ocupar(Carro("Fiat", "Uno", 2020, "ABC1234"))
        with self.assertRaises(EstacionamentoError):
            vaga.ocupar(Carro("VW", "Gol", 2019, "DEF5678"))

    def test_andar_cria_as_propias_vagas(self) -> None:
        andar = Andar(1, 3)
        self.assertEqual(len(andar.vagas), 3)
        self.assertEqual(str(andar.vagas[0]), "Andar 1 - Vaga 1")

    def test_andar_sem_vagas(self) -> None:
        with self.assertRaises(EstacionamentoError):
            Andar(1, 0)

class TestTicket(unittest.TestCase):

    def test_minutos_arredondam_para_cima(self) -> None:
        ticket = Ticket(
            Carro("Fiat", "Uno", 2020, "ABC1234"), Vaga(1, 1), Entrada
        )
        saida = Entrada + timedelta(seconds=61)
        self.assertEqual(ticket.minutos_permanencia(saida), 2)

class TestEstacionamento(unittest.TestCase):

    def setUp(self) -> None:
        self.estacionamento = Estacionamento()
        self.estacionamento.adicionar_andar(2)
        self.estacionamento.adicionar_andar(1)

    def test_entrada_ocupa_primeira_vaga_livre(self) -> None:
        ticket = self.estacionamento.registrar_entrada(
            Carro("Fiat", "Uno", 2020, "ABC1234"), Entrada
        )
        self.assertEqual(ticket.vaga, Vaga(1, 1))
        self.assertTrue(ticket.aberto)
        self.assertFalse(ticket.vaga.livre)

    def test_placa_duplicata(self) -> None:
        self.estacionamento.registrar_entrada(
            Carro("Fiat", "Uno", 2020, "ABC1234"), Entrada
        )
        with self.assertRaises(VeiculoJaEstacionadoError):
            self.estacionamento.registrar_entrada(
                Carro("VW", "Gol", 2019, "ABC1234"), Entrada
            )

    def test_estacionamento_lotado(self) -> None:
        self.estacionamento.registrar_entrada(
            Carro("Fiat", "Uno", 2020, "ABC1234"), Entrada
        )
        self.estacionamento.registrar_entrada(
            Moto("Honda", "CG 160", 2022, "XYZ9876"), Entrada
        )
        self.estacionamento.registrar_entrada(
            Carro("VW", "Gol", 2019, "DEF5678"), Entrada
        )
        with self.assertRaises(EstacionamentoLotadoError):
            self.estacionamento.registrar_entrada(
                Carro("Fiat", "Mobi", 2023, "GHI0001"), Entrada
            )

    def test_saida_de_veiculo_que_nao_esta_no_patio(self) -> None:
        with self.assertRaises(VeiculoNaoEncontradoError):
            self.estacionamento.registrar_saida("ABC1234", Entrada)

    def test_saida_calcula_valor_e_libera_vaga(self) -> None:
        self.estacionamento.registrar_entrada(
            Carro("Fiat", "Uno", 2020, "ABC1234"), Entrada
        )
        saida = Entrada + timedelta(hours=1, minutes=40)
        ticket = self.estacionamento.registrar_saida("abc1234", saida)
        self.assertEqual(ticket.valor_cobrado, 14)
        self.assertFalse(ticket.aberto)
        self.assertTrue(ticket.vaga.livre)
        self.assertEqual(self.estacionamento.veiculos_no_patio(), [])
        self.assertEqual(len(self.estacionamento.movimentacao()), 1)

    def test_saida_antes_da_entrada_nao_altera_nada(self) -> None:
        ticket = self.estacionamento.registrar_entrada(
            Carro("Fiat", "Uno", 2020, "ABC1234"), Entrada
        )
        with self.assertRaises(EstacionamentoError):
            self.estacionamento.registrar_saida(
                "ABC1234", Entrada - timedelta(minutes=1)
            )
        self.assertTrue(ticket.aberto)
        self.assertFalse(ticket.vaga.livre)
        self.assertEqual(len(self.estacionamento.veiculos_no_patio()), 1)

    def test_vagas_por_andar(self) -> None:
        self.estacionamento.registrar_entrada(
            Carro("Fiat", "Uno", 2020, "ABC1234"), Entrada
        )
        self.assertEqual(
            self.estacionamento.vagas_por_andar(), [(1,1,1), (2,1,0)]
        )

if __name__ == "__main__":
    unittest.main()