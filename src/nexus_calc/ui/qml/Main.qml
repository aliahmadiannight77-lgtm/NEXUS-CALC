import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ApplicationWindow {
    id: window

    visible: true
    width: 1440
    height: 900
    minimumWidth: 1050
    minimumHeight: 700
    title: "NEXUS-CALC | Scientific Workspace"

    property bool darkTheme: true
    property int currentPage: 0

    property color backgroundColor: darkTheme ? "#0B1020" : "#F2F5FA"
    property color panelColor: darkTheme ? "#121B2D" : "#FFFFFF"
    property color secondaryColor: darkTheme ? "#1B2940" : "#EDF1F8"
    property color foregroundColor: darkTheme ? "#F1F5FC" : "#172033"
    property color mutedColor: darkTheme ? "#91A0B8" : "#68758A"
    property color accentColor: "#7895FF"
    property color borderColor: darkTheme ? "#293952" : "#DCE3EF"

    property string expression: ""

    function showResponse(response) {
        if (response.success) {
            outputLabel.text = response.result
            statusLabel.text = "محاسبه با موفقیت انجام شد"
            statusLabel.color = "#35C99A"
        } else {
            outputLabel.text = "—"
            statusLabel.text = response.error
            statusLabel.color = "#F07878"
        }
    }

    function runCalculator() {
        if (expression.trim().length === 0)
            return
        showResponse(backend.calculate(expression))
    }

    function runOperation(operation, input, variable, parameter) {
        if (input.trim().length === 0) {
            statusLabel.text = "ابتدا عبارت ریاضی را وارد کن."
            statusLabel.color = "#F07878"
            return
        }
        showResponse(backend.runSymbolic(operation, input, variable, parameter))
    }

    function appendText(value) {
        expression += value
        calculatorInput.text = expression
        calculatorInput.cursorPosition = calculatorInput.text.length
    }

    function clearCalculator() {
        expression = ""
        calculatorInput.text = ""
        outputLabel.text = "0"
        statusLabel.text = ""
    }

    color: backgroundColor

    component ActionButton: Button {
        id: actionButton
        property color buttonColor: accentColor
        property color textColor: "white"

        background: Rectangle {
            radius: 9
            color: actionButton.down ? Qt.darker(actionButton.buttonColor, 1.15)
                                     : actionButton.buttonColor
        }

        contentItem: Text {
            text: actionButton.text
            color: actionButton.textColor
            font.pixelSize: 13
            font.bold: true
            horizontalAlignment: Text.AlignHCenter
            verticalAlignment: Text.AlignVCenter
            elide: Text.ElideRight
        }
    }

    component InputField: TextField {
        color: foregroundColor
        placeholderTextColor: mutedColor
        font.pixelSize: 16
        selectByMouse: true
        leftPadding: 14
        rightPadding: 14

        background: Rectangle {
            radius: 9
            color: secondaryColor
            border.width: 1
            border.color: parent.activeFocus ? accentColor : borderColor
        }
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        Rectangle {
            Layout.preferredWidth: 238
            Layout.fillHeight: true
            color: panelColor
            border.color: borderColor
            border.width: 1

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 20
                spacing: 18

                RowLayout {
                    spacing: 11

                    Rectangle {
                        width: 42
                        height: 42
                        radius: 12
                        color: "#304B91"

                        Text {
                            anchors.centerIn: parent
                            text: "N"
                            color: "white"
                            font.pixelSize: 25
                            font.bold: true
                        }
                    }

                    ColumnLayout {
                        spacing: 1

                        Text {
                            text: "NEXUS"
                            color: foregroundColor
                            font.pixelSize: 20
                            font.bold: true
                            font.letterSpacing: 2
                        }

                        Text {
                            text: "SCIENTIFIC WORKSPACE"
                            color: mutedColor
                            font.pixelSize: 8
                            font.letterSpacing: 1.2
                        }
                    }
                }

                Rectangle {
                    Layout.fillWidth: true
                    height: 1
                    color: borderColor
                }

                Text {
                    text: "WORKSPACE"
                    color: mutedColor
                    font.pixelSize: 10
                    font.bold: true
                    font.letterSpacing: 1.5
                }

                Repeater {
                    model: [
                        ["⌗", "Calculator"],
                        ["ƒ", "Equation Solver"],
                        ["∑", "Symbolic Algebra"],
                        ["∫", "Calculus"]
                    ]

                    delegate: Button {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 45
                        text: modelData[1]

                        background: Rectangle {
                            radius: 9
                            color: currentPage === index
                                   ? (darkTheme ? "#263B65" : "#E5ECFF")
                                   : "transparent"
                        }

                        contentItem: RowLayout {
                            spacing: 13

                            Text {
                                text: modelData[0]
                                color: currentPage === index ? accentColor : mutedColor
                                font.pixelSize: 21
                            }

                            Text {
                                text: modelData[1]
                                color: currentPage === index ? foregroundColor : mutedColor
                                font.pixelSize: 12
                                font.bold: currentPage === index
                                Layout.fillWidth: true
                            }
                        }

                        onClicked: currentPage = index
                    }
                }

                Item { Layout.fillHeight: true }

                Rectangle {
                    Layout.fillWidth: true
                    height: 1
                    color: borderColor
                }

                Button {
                    Layout.fillWidth: true
                    text: darkTheme ? "☼   Light appearance" : "☾   Dark appearance"
                    onClicked: darkTheme = !darkTheme

                    background: Rectangle {
                        radius: 8
                        color: secondaryColor
                    }

                    contentItem: Text {
                        text: parent.text
                        color: foregroundColor
                        font.pixelSize: 12
                        horizontalAlignment: Text.AlignHCenter
                        verticalAlignment: Text.AlignVCenter
                    }
                }

                Text {
                    text: "NEXUS-CALC  •  v0.3.0"
                    color: mutedColor
                    font.pixelSize: 10
                }
            }
        }

        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.margins: 27
            spacing: 19

            RowLayout {
                Layout.fillWidth: true

                ColumnLayout {
                    spacing: 3

                    Text {
                        text: ["Scientific Calculator", "Equation Solver",
                               "Symbolic Algebra", "Calculus"][currentPage]
                        color: foregroundColor
                        font.pixelSize: 25
                        font.bold: true
                    }

                    Text {
                        text: ["Numerical calculations and scientific functions",
                               "Solve symbolic equations in one variable",
                               "Simplify, expand and factor expressions",
                               "Differentiation, integration and limits"][currentPage]
                        color: mutedColor
                        font.pixelSize: 12
                    }
                }

                Item { Layout.fillWidth: true }

                Rectangle {
                    radius: 8
                    color: secondaryColor
                    width: 112
                    height: 34

                    Text {
                        anchors.centerIn: parent
                        text: "●  ENGINE READY"
                        color: "#35C99A"
                        font.pixelSize: 9
                        font.bold: true
                    }
                }
            }

            Rectangle {
                Layout.fillWidth: true
                Layout.fillHeight: true
                radius: 16
                color: panelColor
                border.color: borderColor

                StackLayout {
                    anchors.fill: parent
                    anchors.margins: 25
                    currentIndex: window.currentPage

                    // PAGE 1: CALCULATOR
                    ColumnLayout {
                        spacing: 16

                        Text {
                            text: "NUMERICAL EXPRESSION"
                            color: mutedColor
                            font.pixelSize: 10
                            font.bold: true
                            font.letterSpacing: 1.3
                        }

                        InputField {
                            id: calculatorInput
                            Layout.fillWidth: true
                            Layout.preferredHeight: 62
                            font.pixelSize: 22
                            placeholderText: "مثال: sin(pi/2) + sqrt(25)"
                            onTextChanged: window.expression = text
                            onAccepted: window.runCalculator()
                        }

                        Text {
                            text: "RESULT"
                            color: mutedColor
                            font.pixelSize: 10
                            font.bold: true
                            font.letterSpacing: 1.3
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            Layout.preferredHeight: 105
                            radius: 11
                            color: secondaryColor

                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 16
                                spacing: 5

                                Text {
                                    id: outputLabel
                                    Layout.fillWidth: true
                                    text: "0"
                                    color: accentColor
                                    font.pixelSize: 32
                                    font.bold: true
                                    horizontalAlignment: Text.AlignRight
                                    elide: Text.ElideLeft
                                }

                                Text {
                                    id: statusLabel
                                    Layout.fillWidth: true
                                    text: ""
                                    color: mutedColor
                                    font.pixelSize: 11
                                    horizontalAlignment: Text.AlignRight
                                    wrapMode: Text.Wrap
                                }
                            }
                        }

                        GridLayout {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            columns: 5
                            rowSpacing: 9
                            columnSpacing: 9

                            Repeater {
                                model: [
                                    "sin(", "cos(", "tan(", "sqrt(", "^",
                                    "(", ")", "pi", "e", "/",
                                    "7", "8", "9", "⌫", "*",
                                    "4", "5", "6", "C", "-",
                                    "1", "2", "3", "%", "+",
                                    "0", ".", "00", "=", "ENTER"
                                ]

                                delegate: Button {
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                    Layout.minimumHeight: 43
                                    text: modelData

                                    background: Rectangle {
                                        radius: 8
                                        color: ["=", "ENTER"].includes(text)
                                               ? accentColor
                                               : text === "C"
                                                 ? (darkTheme ? "#482B3A" : "#FBE8EE")
                                                 : secondaryColor
                                        border.color: borderColor
                                    }

                                    contentItem: Text {
                                        text: parent.text
                                        color: ["=", "ENTER"].includes(parent.text)
                                               ? "white"
                                               : parent.text === "C" ? "#F07898" : foregroundColor
                                        font.pixelSize: parent.text.length > 3 ? 11 : 16
                                        font.bold: true
                                        horizontalAlignment: Text.AlignHCenter
                                        verticalAlignment: Text.AlignVCenter
                                    }

                                    onClicked: {
                                        let key = text
                                        if (key === "C") {
                                            window.clearCalculator()
                                        } else if (key === "⌫") {
                                            window.expression = window.expression.slice(0, -1)
                                            calculatorInput.text = window.expression
                                        } else if (key === "=" || key === "ENTER") {
                                            window.runCalculator()
                                        } else {
                                            window.appendText(key)
                                        }
                                    }
                                }
                            }
                        }
                    }

                    // PAGE 2: EQUATION SOLVER
                    ColumnLayout {
                        spacing: 17

                        Text {
                            text: "EQUATION"
                            color: mutedColor
                            font.pixelSize: 10
                            font.bold: true
                        }

                        InputField {
                            id: equationInput
                            Layout.fillWidth: true
                            Layout.preferredHeight: 58
                            placeholderText: "مثال: x^2 - 5*x + 6 = 0"
                        }

                        Text {
                            text: "UNKNOWN VARIABLE"
                            color: mutedColor
                            font.pixelSize: 10
                            font.bold: true
                        }

                        InputField {
                            id: equationVariable
                            Layout.preferredWidth: 220
                            text: "x"
                            placeholderText: "x"
                        }

                        ActionButton {
                            text: "SOLVE EQUATION"
                            Layout.preferredWidth: 220
                            Layout.preferredHeight: 48
                            onClicked: window.runOperation(
                                "solve", equationInput.text,
                                equationVariable.text, "")
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            radius: 12
                            color: secondaryColor

                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 20

                                Text {
                                    text: "SOLUTION"
                                    color: mutedColor
                                    font.pixelSize: 10
                                    font.bold: true
                                }

                                Text {
                                    Layout.fillWidth: true
                                    text: outputLabel.text
                                    color: accentColor
                                    font.pixelSize: 25
                                    font.bold: true
                                    wrapMode: Text.Wrap
                                }

                                Text {
                                    Layout.fillWidth: true
                                    text: statusLabel.text
                                    color: statusLabel.color
                                    font.pixelSize: 12
                                    wrapMode: Text.Wrap
                                }

                                Item { Layout.fillHeight: true }
                            }
                        }
                    }

                    // PAGE 3: SYMBOLIC ALGEBRA
                    ColumnLayout {
                        spacing: 17

                        Text {
                            text: "MATHEMATICAL EXPRESSION"
                            color: mutedColor
                            font.pixelSize: 10
                            font.bold: true
                        }

                        InputField {
                            id: algebraInput
                            Layout.fillWidth: true
                            Layout.preferredHeight: 58
                            placeholderText: "مثال: (x + 2)^2 - x^2"
                        }

                        Text {
                            text: "SELECT OPERATION"
                            color: mutedColor
                            font.pixelSize: 10
                            font.bold: true
                        }

                        GridLayout {
                            Layout.fillWidth: true
                            columns: 3
                            rowSpacing: 12
                            columnSpacing: 12

                            ActionButton {
                                text: "SIMPLIFY"
                                Layout.fillWidth: true
                                Layout.preferredHeight: 52
                                onClicked: window.runOperation("simplify", algebraInput.text, "x", "")
                            }

                            ActionButton {
                                text: "EXPAND"
                                Layout.fillWidth: true
                                Layout.preferredHeight: 52
                                buttonColor: "#536FBA"
                                onClicked: window.runOperation("expand", algebraInput.text, "x", "")
                            }

                            ActionButton {
                                text: "FACTOR"
                                Layout.fillWidth: true
                                Layout.preferredHeight: 52
                                buttonColor: "#397F78"
                                onClicked: window.runOperation("factor", algebraInput.text, "x", "")
                            }

                            ActionButton {
                                text: "EVALUATE"
                                Layout.fillWidth: true
                                Layout.preferredHeight: 52
                                buttonColor: "#6656A5"
                                onClicked: window.runOperation("evaluate", algebraInput.text, "x", "")
                            }
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            radius: 12
                            color: secondaryColor

                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 20

                                Text {
                                    text: "OUTPUT"
                                    color: mutedColor
                                    font.pixelSize: 10
                                    font.bold: true
                                }

                                Text {
                                    Layout.fillWidth: true
                                    text: outputLabel.text
                                    color: accentColor
                                    font.pixelSize: 25
                                    font.bold: true
                                    wrapMode: Text.Wrap
                                }

                                Text {
                                    Layout.fillWidth: true
                                    text: statusLabel.text
                                    color: statusLabel.color
                                    font.pixelSize: 12
                                    wrapMode: Text.Wrap
                                }

                                Item { Layout.fillHeight: true }
                            }
                        }
                    }

                    // PAGE 4: CALCULUS
                    ColumnLayout {
                        spacing: 13

                        Text {
                            text: "FUNCTION"
                            color: mutedColor
                            font.pixelSize: 10
                            font.bold: true
                        }

                        InputField {
                            id: calculusInput
                            Layout.fillWidth: true
                            Layout.preferredHeight: 54
                            placeholderText: "مثال: x^3 + 2*x^2 + sin(x)"
                        }

                        RowLayout {
                            Layout.fillWidth: true

                            ColumnLayout {
                                Layout.fillWidth: true
                                Text {
                                    text: "VARIABLE"
                                    color: mutedColor
                                    font.pixelSize: 10
                                }
                                InputField {
                                    id: calculusVariable
                                    Layout.fillWidth: true
                                    text: "x"
                                }
                            }

                            ColumnLayout {
                                Layout.fillWidth: true
                                Text {
                                    text: "ORDER / LIMIT POINT"
                                    color: mutedColor
                                    font.pixelSize: 10
                                }
                                InputField {
                                    id: calculusParameter
                                    Layout.fillWidth: true
                                    text: "1"
                                }
                            }
                        }

                        GridLayout {
                            Layout.fillWidth: true
                            columns: 3
                            rowSpacing: 10
                            columnSpacing: 10

                            ActionButton {
                                text: "DERIVATIVE"
                                Layout.fillWidth: true
                                Layout.preferredHeight: 48
                                onClicked: window.runOperation(
                                    "differentiate", calculusInput.text,
                                    calculusVariable.text, calculusParameter.text)
                            }

                            ActionButton {
                                text: "INTEGRAL"
                                Layout.fillWidth: true
                                Layout.preferredHeight: 48
                                buttonColor: "#397F78"
                                onClicked: window.runOperation(
                                    "integrate", calculusInput.text,
                                    calculusVariable.text, "")
                            }

                            ActionButton {
                                text: "LIMIT"
                                Layout.fillWidth: true
                                Layout.preferredHeight: 48
                                buttonColor: "#6656A5"
                                onClicked: window.runOperation(
                                    "limit", calculusInput.text,
                                    calculusVariable.text, calculusParameter.text)
                            }
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            radius: 12
                            color: secondaryColor

                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 20

                                Text {
                                    text: "RESULT"
                                    color: mutedColor
                                    font.pixelSize: 10
                                    font.bold: true
                                }

                                Text {
                                    Layout.fillWidth: true
                                    text: outputLabel.text
                                    color: accentColor
                                    font.pixelSize: 25
                                    font.bold: true
                                    wrapMode: Text.Wrap
                                }

                                Text {
                                    Layout.fillWidth: true
                                    text: statusLabel.text
                                    color: statusLabel.color
                                    font.pixelSize: 12
                                    wrapMode: Text.Wrap
                                }

                                Item { Layout.fillHeight: true }
                            }
                        }
                    }
                }
            }

            RowLayout {
                Layout.fillWidth: true

                Text {
                    text: "NEXUS-CALC  /  Scientific Computing Environment"
                    color: mutedColor
                    font.pixelSize: 10
                }

                Item { Layout.fillWidth: true }

                Text {
                    text: "SymPy  •  Python  •  PySide6"
                    color: mutedColor
                    font.pixelSize: 10
                }
            }
        }
    }
}
