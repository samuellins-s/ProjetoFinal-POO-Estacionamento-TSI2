from __future__ import annotations

from datetime import datetime, timedelta

from model.estacionamento import Estacionamento
from model.veiculos import Carro, Moto

QUANTIDADE_ANDARES = 2
VAGAS_POR_ANDAR = 3


def carregar_dados(estacionamento: Estacionamento) -> None:
    """Cria os andares e coloca alguns veículos de exemplo no pátio."""
    for _ in range(QUANTIDADE_ANDARES):
        estacionamento.adicionar_andar(VAGAS_POR_ANDAR)

    agora = datetime.now()
    exemplos = [
        (Carro("Fiat", "Uno", 2020, "ABC1234"), timedelta(minutes=40)),
        (Moto("Honda", "CG 160", 2022, "XYZ9876"), timedelta(minutes=25)),
        (Carro("Chevrolet", "Onix", 2021, "DEF5678"),
         timedelta(hours=1, minutes=40)),
        (Moto("Yamaha", "Fazer", 2019, "MOT2025"),
         timedelta(hours=2, minutes=10)),
    ]
    for veiculo, tempo_no_patio in exemplos:
        estacionamento.registrar_entrada(veiculo, agora - tempo_no_patio)
