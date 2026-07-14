"""Calculator"""
import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QLineEdit,
    QPushButton,
)
from PySide6.QtCore import Qt


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Calculator")
        self.setFixedWidth(320)

        self.expression = ""

        self.display = QLineEdit("0")
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFixedHeight(50)
        self.display.setStyleSheet("font-size: 24px; padding: 8px;")

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.display)

        grid = QGridLayout()
        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("/", 0, 3),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("*", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("C", 3, 0), ("0", 3, 1), ("=", 3, 2), ("+", 3, 3),
        ]

        for text, row, col in buttons:
            button = QPushButton(text)
            button.setFixedHeight(45)
            button.setStyleSheet("font-size: 16px;")
            button.clicked.connect(self.make_handler(text))
            grid.addWidget(button, row, col)

        main_layout.addLayout(grid)
        self.setLayout(main_layout)

    def make_handler(self, key):
        def handler():
            self.on_key_pressed(key)
        return handler

    def on_key_pressed(self, key):
        if key == "C":
            self.expression = ""
        elif key == "=":
            self.evaluate_expression()
            return
        else:
            if self.expression == "Error":
                self.expression = ""
            self.expression += key

        self.update_display()

    def evaluate_expression(self):
        try:
            if not self.expression or any(
                ch not in "0123456789+-*/. " for ch in self.expression
            ):
                raise ValueError("Invalid expression")

            result = eval(self.expression, {"__builtins__": {}}, {})
            result = round(result, 10)
            self.expression = str(result)
        except ZeroDivisionError:
            self.expression = "Error: divide by 0"
        except Exception:
            self.expression = "Error"

        self.update_display()

    def update_display(self):
        self.display.setText(self.expression if self.expression else "0")


def main():
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
