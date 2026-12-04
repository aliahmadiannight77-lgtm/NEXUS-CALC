"""Application entry point."""

import sys
from PySide6.QtWidgets import QApplication
from nexus_calc.ui.window import CalculatorWindow


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("NEXUS CALC")

    window = CalculatorWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
