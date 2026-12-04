import sys

from PySide6.QtWidgets import QApplication

from data.carga_inicial import carregar_dados
from interface.janela_principal import JanelaPrincipal
from model.estacionamento import Estacionamento

if __name__ == "__main__":
    app = QApplication(sys.argv)
    estacionamento = Estacionamento()
    carregar_dados(estacionamento)
    janela = JanelaPrincipal(estacionamento)
    janela.show()
    app.exec()