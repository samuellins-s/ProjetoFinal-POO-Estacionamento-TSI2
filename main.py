import sys

from PySide6.QtWidgets import QApplication

from interface.janela_principal import JanelaPrincipal
from model.estacionamento import Estacionamento

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = JanelaPrincipal(Estacionamento())
    janela.show()
    app.exec()