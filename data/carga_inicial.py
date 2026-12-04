from __future__ import annotations

from datetime import datetime, timedelta

from model.estacionamento import Estacionamento
from model.tarifa import Tarifa
from model.veiculos import Carro, Moto

QUANTIDADE_ANDARES = 2
VAGAS_POR_ANDAR = 3

PRECO_HORA_CARRO = 8.0
FRACAO_CARRO = 2.0
PRECO_HORA_MOTO = 4.0
FRACAO_MOTO = 1.0


def _definir_tarifas() -> None:
    """Define o valor da hora e da fração de 15 min de cada tipo (F1)."""
    Carro.definir_tarifa(Tarifa(PRECO_HORA_CARRO, FRACAO_CARRO))
    Moto.definir_tarifa(Tarifa(PRECO_HORA_MOTO, FRACAO_MOTO))


def _criar_andares(estacionamento: Estacionamento) -> None:
    """Cria os andares do estacionamento, todos com a mesma quantidade de vagas."""
    for _ in range(QUANTIDADE_ANDARES):
        estacionamento.adicionar_andar(VAGAS_POR_ANDAR)


def _registrar_movimentacao_encerrada(
    estacionamento: Estacionamento, agora: datetime
) -> None:
    """Registra veículos que já entraram e saíram, para preencher o histórico (F5)."""
    carro = Carro("Volkswagen", "Gol", 2018, "GOL2018")
    entrada_carro = agora - timedelta(hours=4)
    saida_carro = entrada_carro + timedelta(hours=1, minutes=20)
    estacionamento.registrar_entrada(carro, entrada_carro)
    estacionamento.registrar_saida(carro.placa, saida_carro)

    moto = Moto("Honda", "Biz", 2021, "BIZ2021")
    entrada_moto = agora - timedelta(hours=3)
    saida_moto = entrada_moto + timedelta(minutes=50)
    estacionamento.registrar_entrada(moto, entrada_moto)
    estacionamento.registrar_saida(moto.placa, saida_moto)


def _registrar_veiculos_no_patio(
    estacionamento: Estacionamento, agora: datetime
) -> None:
    """Registra veículos que continuam no pátio (F4 e F6)."""
    estacionamento.registrar_entrada(
        Carro("Chevrolet", "Onix", 2021, "DEF5678"),
        agora - timedelta(hours=2, minutes=10),
    )
    estacionamento.registrar_entrada(
        Moto("Yamaha", "Fazer", 2019, "MOT2025"),
        agora - timedelta(hours=1, minutes=40),
    )
    estacionamento.registrar_entrada(
        Carro("Fiat", "Uno", 2020, "ABC1234"),
        agora - timedelta(minutes=40),
    )
    estacionamento.registrar_entrada(
        Moto("Honda", "CG 160", 2022, "XYZ9876"),
        agora - timedelta(minutes=25),
    )


def carregar_dados(estacionamento: Estacionamento) -> None:
    """Preenche o estacionamento com tarifas, andares, vagas e veículos de exemplo."""
    _definir_tarifas()
    _criar_andares(estacionamento)

    agora = datetime.now()
    _registrar_movimentacao_encerrada(estacionamento, agora)
    _registrar_veiculos_no_patio(estacionamento, agora)