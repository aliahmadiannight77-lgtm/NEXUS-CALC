"""NEXUS CALC desktop interface."""

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit
)
from PySide6.QtCore import Qt

from nexus_calc.core.evaluator import calculate
from nexus_calc.history.storage import History


class CalculatorWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("NEXUS CALC | Scientific Calculator")
        self.resize(1050, 720)

        self.history = History()

        root = QWidget()
        self.setCentralWidget(root)

        layout = QVBoxLayout(root)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(18)

        header = QLabel("NEXUS CALC")
        header.setObjectName("header")
        layout.addWidget(header)

        subtitle = QLabel("ADVANCED SCIENTIFIC COMPUTING PLATFORM")
        subtitle.setObjectName("subtitle")
        layout.addWidget(subtitle)

        self.expression = QLineEdit()
        self.expression.setPlaceholderText(
            "Enter expression: sqrt(144) + sin(pi/2)"
        )
        self.expression.setMinimumHeight(65)
        self.expression.returnPressed.connect(self.run_calculation)
        layout.addWidget(self.expression)

        buttons = QHBoxLayout()

        for symbol in ["7", "8", "9", "/", "4", "5", "6", "*",
                       "1", "2", "3", "-", "0", ".", "(", ")", "+"]:
            button = QPushButton(symbol)
            button.setMinimumHeight(48)
            button.clicked.connect(
                lambda checked=False, s=symbol: self.expression.insert(s)
            )
            buttons.addWidget(button)

        layout.addLayout(buttons)

        controls = QHBoxLayout()

        calculate_button = QPushButton("CALCULATE")
        calculate_button.setObjectName("primary")
        calculate_button.setMinimumHeight(55)
        calculate_button.clicked.connect(self.run_calculation)
        controls.addWidget(calculate_button)

        clear_button = QPushButton("CLEAR")
        clear_button.setMinimumHeight(55)
        clear_button.clicked.connect(self.clear)
        controls.addWidget(clear_button)

        layout.addLayout(controls)

        result_title = QLabel("RESULT")
        result_title.setObjectName("section")
        layout.addWidget(result_title)

        self.result = QLabel("Ready for calculation")
        self.result.setObjectName("result")
        self.result.setTextInteractionFlags(Qt.TextSelectableByMouse)
        layout.addWidget(self.result)

        history_title = QLabel("CALCULATION HISTORY")
        history_title.setObjectName("section")
        layout.addWidget(history_title)

        self.history_view = QTextEdit()
        self.history_view.setReadOnly(True)
        layout.addWidget(self.history_view)

        self.load_history()

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #10131d;
                color: #e8ecf5;
                font-family: 'DejaVu Sans';
                font-size: 14px;
            }
            QLabel#header {
                font-size: 34px;
                font-weight: bold;
                color: #8b9cff;
            }
            QLabel#subtitle {
                color: #7c89a8;
                letter-spacing: 3px;
                font-size: 11px;
            }
            QLabel#section {
                color: #9daeff;
                font-weight: bold;
                font-size: 13px;
            }
            QLineEdit, QTextEdit {
                background: #191f30;
                border: 1px solid #303b58;
                border-radius: 10px;
                padding: 14px;
                color: #ffffff;
                selection-background-color: #657cff;
            }
            QPushButton {
                background: #202940;
                border: 1px solid #364466;
                border-radius: 9px;
                padding: 10px;
                color: #edf0ff;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #34466d;
            }
            QPushButton#primary {
                background: #586dff;
                border: none;
                font-size: 15px;
            }
            QPushButton#primary:hover {
                background: #7183ff;
            }
            QLabel#result {
                background: #191f30;
                border: 1px solid #303b58;
                border-radius: 10px;
                padding: 20px;
                color: #8fffc1;
                font-size: 23px;
            }
        """)

    def run_calculation(self):
        expression = self.expression.text().strip()

        try:
            value = calculate(expression)
            self.result.setText(str(value))
            self.history.add(expression, value)
            self.load_history()
        except Exception as exc:
            self.result.setText(f"Error: {exc}")

    def load_history(self):
        items = self.history.read()
        lines = [
            f"{item['expression']} = {item['result']}"
            for item in reversed(items[-50:])
        ]
        self.history_view.setPlainText("\n".join(lines))

    def clear(self):
        self.expression.clear()
        self.result.setText("Ready for calculation")
