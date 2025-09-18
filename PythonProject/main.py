import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QGridLayout
from PyQt5.QtGui import QFont, QPixmap

class MathApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Python тілінде қарапайым визуалды бағдарлама құру")
        self.resize(600, 400)

        top_label = QLabel("Python 3 + PyQt5")
        top_label.setFont(QFont("Arial", 18, QFont.Bold))
        top_label.setStyleSheet("color: black;")

        formula = QLabel()
        pixmap = QPixmap("formula.png")

        pixmap = pixmap.scaledToHeight(120)
        formula.setPixmap(pixmap)

        vbox_top = QVBoxLayout()
        vbox_top.addWidget(top_label, 0)
        vbox_top.addWidget(formula, 0)

        label_a = QLabel("a =")
        self.input_a = QLineEdit()
        label_b = QLabel("b =")
        self.input_b = QLineEdit()
        label_x = QLabel("x =")
        self.input_x = QLineEdit()

        self.label_result = QLabel("Жауап: ")

        grid_inputs = QGridLayout()
        grid_inputs.addWidget(label_a, 0, 0)
        grid_inputs.addWidget(self.input_a, 0, 1)
        grid_inputs.addWidget(label_b, 1, 0)
        grid_inputs.addWidget(self.input_b, 1, 1)
        grid_inputs.addWidget(label_x, 2, 0)
        grid_inputs.addWidget(self.input_x, 2, 1)
        grid_inputs.addWidget(self.label_result, 3, 0, 1, 2)

        btn_calc = QPushButton("Шешу")
        btn_clear = QPushButton("Тазалау")
        btn_exit = QPushButton("Шығу")

        btn_calc.clicked.connect(self.calculate)
        btn_clear.clicked.connect(self.clearFields)
        btn_exit.clicked.connect(self.close)

        hbox_buttons = QHBoxLayout()
        hbox_buttons.addWidget(btn_calc)
        hbox_buttons.addWidget(btn_clear)
        hbox_buttons.addWidget(btn_exit)

        vbox_main = QVBoxLayout()
        vbox_main.addLayout(vbox_top)
        vbox_main.addLayout(grid_inputs)
        vbox_main.addLayout(hbox_buttons)

        self.setLayout(vbox_main)

    def calculate(self):
        try:
            a = float(self.input_a.text())
            b = float(self.input_b.text())
            x = float(self.input_x.text())

            if x > 6:
                y = a / x + b / (x**2)
            else:
                y = a**2 * (x + b)

            self.label_result.setText(f"Жауап: {y:.2f}")
        except:
            self.label_result.setText("Қате енгізу!")

    def clearFields(self):
        self.input_a.clear()
        self.input_b.clear()
        self.input_x.clear()
        self.label_result.setText("Жауап: ")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MathApp()
    window.show()
    sys.exit(app.exec_())