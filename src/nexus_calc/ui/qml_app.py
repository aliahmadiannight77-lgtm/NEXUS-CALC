import sys
from pathlib import Path

from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle

from nexus_calc.ui.bridge import CalculatorBridge


def main():
    QQuickStyle.setStyle("Fusion")

    app = QGuiApplication(sys.argv)
    app.setApplicationName("NEXUS-CALC")
    app.setOrganizationName("NEXUS")

    engine = QQmlApplicationEngine()

    backend = CalculatorBridge()
    engine.rootContext().setContextProperty("backend", backend)

    qml_file = Path(__file__).parent / "qml" / "Main.qml"
    engine.load(str(qml_file))

    if not engine.rootObjects():
        print("ERROR: Could not load the QML interface.")
        return 1

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
