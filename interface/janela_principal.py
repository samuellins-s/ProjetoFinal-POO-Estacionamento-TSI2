from PySide6.QtCore import Slot
from PySide6.QtWidgets import (
    QComboBox, QDialog, QLabel, QLineEdit, QMainWindow, QMessageBox,
    QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget,
)

from model.excecoes import EstacionamentoError
from model.tarifa import Tarifa
from model.veiculos import Carro, Moto

class Formulario(QDialog):
    def __init__(self, titulo, estacionamento, parent=None) -> None:
        super().__init__(parent)
        self.est = estacionamento
        self.setWindowTitle(titulo)
        self.caixa = QVBoxLayout()
        self.setLayout(self.caixa)

    def campo(self, rotulo, valor="") -> QLineEdit:
        campo = QLineEdit(valor)
        self.caixa.addWidget(QLabel(rotulo))
        self.caixa.addWidget(campo)
        return campo

    def botao(self, texto, slot) -> None:
        botao = QPushButton(texto)
        botao.clicked.connect(slot)
        self.caixa.addWidget(botao)

    def executar(self, acao) -> None:
        try:
            mensagem = acao()
        except EstacionamentoError as erro:
            QMessageBox.warning(self, type(erro).__name__, str(erro))
        except ValueError:
            QMessageBox.warning(self, "Entrada inválida!", "Confira os campos!")
        else:
            QMessageBox.information(self, "Sucesso!", mensagem)
            self.accept()

class DialogoF1(Formulario):
    def __init__(self, est, parent=None) -> None:
        super().__init__("F1 - Configuração", est, parent)
        self.andares = self.campo("Quantidade de andares:")
        self.vagas = self.campo("Vagas por andar:")
        self.carro_hora = self.campo("Carro - Valor da hora:", "8")
        self.carro_fracao = self.campo("Carro - Valor por fração:", "2")
        self.moto_hora = self.campo("Moto - Valor da hora:", "4")
        self.moto_fracao = self.campo("Moto - Valor da fração:", "1")
        self.botao("Salvar", self.salvar)

    @Slot()
    def salvar(self) -> None:
        def acao():
            Carro.tarifa = Tarifa(float(self.carro_hora.text()), float(self.carro_fracao.text()))
            Moto.tarifa = Tarifa(float(self.moto_hora.text()), float(self.moto_fracao.text()))
            for _ in range(int(self.andares.text())):
                self.est.adicionar_andar(int(self.vagas.text()))
            return "Configuração salva!"
        self.executar(acao)

class DialogoF2(Formulario):
    def __init__(self, est, parent=None) -> None:
        super().__init__("F2 - Entrada", est, parent)
        self.tipo = QComboBox()
        self.tipo.addItems(["Carro", "Moto"])
        self.caixa.addWidget(QLabel("Tipo:"))
        self.caixa.addWidget(self.tipo)
        self.marca = self.campo("Marca:")
        self.modelo = self.campo("Modelo:")
        self.ano = self.campo("Ano:")
        self.placa = self.campo("Placa:")
        self.placa.setMaxLength(7)
        self.botao("Registrar entrada", self.registrar)

    @Slot()
    def registrar(self) -> None:
        def acao():
            classe = Carro if self.tipo.currentText() == "Carro" else Moto
            veiculo = classe(self.marca.text(), self.modelo.text(),
                             int(self.ano.text()), self.placa.text().upper())
            return str(self.est.registrar_entrada(veiculo))
        self.executar(acao)

class DialogoF3(Formulario):
    def __init__(self, est, parent=None) -> None:
        super().__init__("F3 - Saída e cobrança", est, parent)
        self.placa = self.campo("Placa:")
        self.placa.setMaxLength(7)
        self.botao("Registrar saída", self.registrar)

    @Slot()
    def registrar(self) -> None:
        def acao():
            t = self.est.registrar_saida(self.placa.text())
            return (f"Placa: {t.veiculo.placa}\n{t.vaga}\n"
                    f"Permanência: {t.minutos_permanencia(t.saida)} min\n"
                    f"Valor: R$ {t.valor_cobrado:.2f}\n\nVaga Liberada")
        self.executar(acao)

class JanelaPrincipal(QMainWindow):
    def  __init__(self, estacionamento) -> None:
        super().__init__()
        self.est = estacionamento
        self.setWindowTitle("Sistema de Estacionamento:")
        self.resize(350, 250)

        acoes = [
            ("F1 - Configuração", lambda: DialogoF1(self.est, self).exec()),
            ("F2 - Entrada", lambda: DialogoF2(self.est, self).exec()),
            ("F3 - Saída e cobrança", lambda: DialogoF3(self.est, self).exec()),
            ("F4 - Veículos no pátio", self.listar_patio),
            ("F5 - Movimentação", self.listar_movimentacao),
            ("F6 - Vagas por andar", self.listar_vagas),
            ("Resetar Estacionamento", self.resetar),
        ]

        caixa = QVBoxLayout()
        for texto, acao in acoes:
            botao = QPushButton(texto)
            botao.clicked.connect(acao)
            caixa.addWidget(botao)
        centro = QWidget()
        centro.setLayout(caixa)
        self.setCentralWidget(centro)

    def mostrar_tabela(self, titulo, colunas, linhas) -> None:
        janela = QDialog(self)
        janela.setWindowTitle(titulo)
        janela.resize(600, 350)

        tabela = QTableWidget(len(linhas), len(colunas))
        tabela.setHorizontalHeaderLabels(colunas)
        for i, linha in enumerate(linhas):
            for j, valor in enumerate(linha):
                tabela.setItem(i, j, QTableWidgetItem(str(valor)))

        caixa = QVBoxLayout()
        caixa.addWidget(tabela)
        janela.setLayout(caixa)
        janela.exec()

    @Slot()
    def listar_patio(self) -> None:
        linhas = [
            (t.veiculo.placa, type(t.veiculo).__name__, t.vaga.andar,
             t.vaga.numero, f"{t.entrada:%d/%m %H:%M}")
             for t in self.est.veiculos_no_patio()]
        self.mostrar_tabela("F4 - Veículos no pátio",
                            ["Placa", "Tipo", "Andar", "Vaga", "Entrada"], linhas)

    @Slot()
    def listar_movimentacao(self) -> None:
        linhas = []
        for t in self.est.movimentacao():
            saida = f"{t.saida:%d/%m %H:%M}" if t.saida else "-"
            valor = f"R$ {t.valor_cobrado:.2f}" if t.valor_cobrado is not None else "-"
            linhas.append((t.veiculo.placa, f"{t.entrada:%d/%m %H:%M}", saida, valor))
        self.mostrar_tabela("F5 - Movimentação",
                            ["Placa", "Entrada", "Saída", "Valor"], linhas)

    @Slot()
    def listar_vagas(self) -> None:
        self.mostrar_tabela("F6 - Vagas por andar",
                            ["Andar", "Livres", "Ocupadas"],
                            self.est.vagas_por_andar())

    @Slot()
    def resetar(self) -> None:
        resposta = QMessageBox.question(
            self, "Resetar Estacionamento",
            "Isso apaga andares, veículos e movimentação. Continuar?")
        if resposta == QMessageBox.StandardButton.Yes:
            self.est.resetar()
            QMessageBox.information(self, "Sucesso!", "Sistema resetado.")