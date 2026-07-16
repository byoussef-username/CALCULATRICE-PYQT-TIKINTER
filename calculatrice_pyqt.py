import sys
from PyQt5.QtWidgets import QApplication, QWidget, QGridLayout, QLineEdit, QPushButton, QVBoxLayout


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculatrice PyQt youssef")

        self.display = QLineEdit()
        self.display.setFixedHeight(40)
        self.display.setStyleSheet("font-size: 20px;")

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.display)

        grid = QGridLayout()
        buttons = [
            '7', '8', '9', '+',
            '4', '5', '6', '-',
            '1', '2', '3', '*',
            '0', '.', '=', '/',
        ]

        positions = [(r, c) for r in range(4) for c in range(4)]
        for pos, text in zip(positions, buttons):
            btn = QPushButton(text)
            btn.setFixedSize(50, 50)
            if text == '=':
                btn.clicked.connect(self.calculate)
            else:
                btn.clicked.connect(lambda checked, t=text: self.press(t))
            grid.addWidget(btn, *pos)

        clear_btn = QPushButton("Clear")
        clear_btn.clicked.connect(self.clear)

        main_layout.addLayout(grid)
        main_layout.addWidget(clear_btn)
        self.setLayout(main_layout)

    def press(self, value):
        self.display.setText(self.display.text() + value)

    def clear(self):
        self.display.setText("")

    def calculate(self):
        try:
            result = eval(self.display.text())
            self.display.setText(str(result))
        except ZeroDivisionError:
            self.display.setText("Error: Div by 0")
        except (SyntaxError, NameError):
            self.display.setText("Error: Invalid input")


app = QApplication(sys.argv)
calc = Calculator()
calc.show()
sys.exit(app.exec_())
