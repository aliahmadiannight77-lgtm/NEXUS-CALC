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

    title: "NEXUS-CALC | Scientific Calculator"

    property bool darkTheme: true
    property color backgroundColor: darkTheme ? "#0B1020" : "#F2F5FA"
    property color panelColor: darkTheme ? "#121A2B" : "#FFFFFF"
    property color secondaryColor: darkTheme ? "#1A263B" : "#E9EEF6"
    property color foregroundColor: darkTheme ? "#F1F5FC" : "#172033"
    property color mutedColor: darkTheme ? "#8492AA" : "#69758A"
    property color accentColor: "#6C8CFF"
    property color borderColor: darkTheme ? "#26344D" : "#DCE3EF"

    property string expression: ""

    function appendText(value) {
        expression += value
        inputField.text = expression
        inputField.cursorPosition = inputField.text.length
    }

    function clearInput() {
        expression = ""
        inputField.text = ""
        resultLabel.text = "0"
        errorLabel.text = ""
    }

    function runCalculation() {
        if (expression.trim().length === 0)
            return

        let response = backend.calculate(expression)

        if (response.success) {
            resultLabel.text = response.result
            errorLabel.text = ""
        } else {
            errorLabel.text = response.error
        }
    }

    color: backgroundColor

    Rectangle {
        anchors.fill: parent
        color: backgroundColor
    }

    RowLayout {
        anchors.fill: parent
        spacing: 0

        // Sidebar
        Rectangle {
            Layout.preferredWidth: 235
            Layout.fillHeight: true
            color: panelColor
            border.color: borderColor
            border.width: 1

            ColumnLayout {
                anchors.fill: parent
                anchors.margins: 20
                spacing: 22

                RowLayout {
                    spacing: 10

                    Rectangle {
                        width: 38
                        height: 38
                        radius: 11
                        color: "#263D78"

                        Text {
                            anchors.centerIn: parent
                            text: "N"
                            color: "white"
                            font.pixelSize: 23
                            font.bold: true
                        }
                    }

                    ColumnLayout {
                        spacing: 1

                        Text {
                            text: "NEXUS"
                            color: foregroundColor
                            font.pixelSize: 19
                            font.bold: true
                            font.letterSpacing: 2
                        }

                        Text {
                            text: "SCIENTIFIC"
                            color: mutedColor
                            font.pixelSize: 9
                            font.letterSpacing: 2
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
                        ["⌁", "Graphing"],
                        ["▦", "Matrices"],
                        ["∫", "Calculus"],
                        ["↔", "Unit Converter"]
                    ]

                    delegate: Rectangle {
                        Layout.fillWidth: true
                        height: 43
                        radius: 9
                        color: index === 0
                               ? (darkTheme ? "#24365D" : "#E6EDFF")
                               : "transparent"

                        RowLayout {
                            anchors.fill: parent
                            anchors.leftMargin: 12
                            spacing: 13

                            Text {
                                text: modelData[0]
                                color: index === 0 ? accentColor : mutedColor
                                font.pixelSize: 20
                            }

                            Text {
                                text: modelData[1]
                                color: index === 0 ? foregroundColor : mutedColor
                                font.pixelSize: 13
                                font.weight: index === 0 ? Font.DemiBold : Font.Normal
                            }
                        }
                    }
                }

                Item {
                    Layout.fillHeight: true
                }

                Rectangle {
                    Layout.fillWidth: true
                    height: 1
                    color: borderColor
                }

                Button {
                    Layout.fillWidth: true
                    text: darkTheme ? "☼   Light appearance" : "☾   Dark appearance"

                    onClicked: window.darkTheme = !window.darkTheme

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
                    text: "NEXUS-CALC  •  v0.2.0"
                    color: mutedColor
                    font.pixelSize: 10
                }
            }
        }

        // Main workspace
        ColumnLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            Layout.margins: 26
            spacing: 20

            RowLayout {
                Layout.fillWidth: true

                ColumnLayout {
                    spacing: 4

                    Text {
                        text: "Scientific Calculator"
                        color: foregroundColor
                        font.pixelSize: 25
                        font.bold: true
                    }

                    Text {
                        text: "Advanced mathematical workspace"
                        color: mutedColor
                        font.pixelSize: 12
                    }
                }

                Item {
                    Layout.fillWidth: true
                }

                Rectangle {
                    radius: 8
                    color: secondaryColor
                    implicitWidth: 105
                    implicitHeight: 34

                    Text {
                        anchors.centerIn: parent
                        text: "●  ENGINE READY"
                        color: "#39C99A"
                        font.pixelSize: 9
                        font.bold: true
                    }
                }
            }

            RowLayout {
                Layout.fillWidth: true
                Layout.fillHeight: true
                spacing: 20

                // Calculator panel
                Rectangle {
                    Layout.fillWidth: true
                    Layout.fillHeight: true
                    Layout.minimumWidth: 520
                    radius: 16
                    color: panelColor
                    border.color: borderColor

                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 22
                        spacing: 18

                        RowLayout {
                            Layout.fillWidth: true

                            Text {
                                text: "EXPRESSION"
                                color: mutedColor
                                font.pixelSize: 10
                                font.bold: true
                                font.letterSpacing: 1.4
                            }

                            Item {
                                Layout.fillWidth: true
                            }

                            Text {
                                text: "RAD"
                                color: accentColor
                                font.pixelSize: 10
                                font.bold: true
                            }
                        }

                        TextField {
                            id: inputField

                            Layout.fillWidth: true
                            Layout.preferredHeight: 65

                            placeholderText: "Enter a mathematical expression..."
                            color: foregroundColor
                            placeholderTextColor: mutedColor
                            font.pixelSize: 22
                            selectByMouse: true

                            background: Rectangle {
                                radius: 10
                                color: secondaryColor
                                border.color: inputField.activeFocus
                                             ? accentColor : borderColor
                            }

                            onTextChanged: window.expression = text
                            onAccepted: window.runCalculation()
                        }

                        RowLayout {
                            Layout.fillWidth: true

                            Text {
                                text: "RESULT"
                                color: mutedColor
                                font.pixelSize: 10
                                font.bold: true
                                font.letterSpacing: 1.4
                            }

                            Item {
                                Layout.fillWidth: true
                            }

                            Text {
                                text: "DECIMAL"
                                color: mutedColor
                                font.pixelSize: 9
                            }
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            Layout.preferredHeight: 105
                            radius: 11
                            color: darkTheme ? "#0D1728" : "#F5F7FC"
                            border.color: borderColor

                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 17
                                spacing: 5

                                Text {
                                    id: resultLabel
                                    Layout.fillWidth: true
                                    text: "0"
                                    color: accentColor
                                    font.pixelSize: 34
                                    font.bold: true
                                    horizontalAlignment: Text.AlignRight
                                    elide: Text.ElideLeft
                                }

                                Text {
                                    id: errorLabel
                                    Layout.fillWidth: true
                                    text: ""
                                    color: "#F07878"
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
                            rowSpacing: 10
                            columnSpacing: 10

                            Repeater {
                                model: [
                                    ["sin(", true], ["cos(", true],
                                    ["tan(", true], ["sqrt(", true],
                                    ["^", true],

                                    ["(", true], [")", true],
                                    ["pi", true], ["e", true],
                                    ["÷", true],

                                    ["7", false], ["8", false],
                                    ["9", false], ["⌫", true],
                                    ["×", true],

                                    ["4", false], ["5", false],
                                    ["6", false], ["C", true],
                                    ["−", true],

                                    ["1", false], ["2", false],
                                    ["3", false], ["%", true],
                                    ["+", true],

                                    ["0", false], [".", false],
                                    ["00", false], ["=", true],
                                    ["ENTER", true]
                                ]

                                delegate: Button {
                                    Layout.fillWidth: true
                                    Layout.fillHeight: true
                                    Layout.minimumHeight: 49

                                    text: modelData[0]

                                    property bool special: modelData[1]

                                    background: Rectangle {
                                        radius: 9
                                        color: text === "=" || text === "ENTER"
                                               ? accentColor
                                               : (text === "C"
                                                  ? (darkTheme ? "#482B3A" : "#FBE8EE")
                                                  : (special
                                                     ? secondaryColor
                                                     : (darkTheme ? "#1A263A" : "#F1F4F9")))
                                        border.color: borderColor
                                        border.width: 1
                                    }

                                    contentItem: Text {
                                        text: parent.text
                                        color: parent.text === "=" || parent.text === "ENTER"
                                               ? "white"
                                               : (parent.text === "C"
                                                  ? "#F07898"
                                                  : foregroundColor)
                                        font.pixelSize: parent.text.length > 3 ? 12 : 17
                                        font.bold: true
                                        horizontalAlignment: Text.AlignHCenter
                                        verticalAlignment: Text.AlignVCenter
                                    }

                                    onClicked: {
                                        let key = text

                                        if (key === "C") {
                                            window.clearInput()
                                        } else if (key === "⌫") {
                                            window.expression = window.expression.slice(0, -1)
                                            inputField.text = window.expression
                                        } else if (key === "=" || key === "ENTER") {
                                            window.runCalculation()
                                        } else {
                                            if (key === "×")
                                                key = "*"
                                            else if (key === "÷")
                                                key = "/"
                                            else if (key === "−")
                                                key = "-"

                                            window.appendText(key)
                                        }
                                    }
                                }
                            }
                        }

                        Text {
                            text: "Supported: +  −  ×  ÷  ^  sin  cos  tan  sqrt  log  ln  pi  e"
                            color: mutedColor
                            font.pixelSize: 10
                            wrapMode: Text.Wrap
                        }
                    }
                }

                // History panel
                Rectangle {
                    Layout.preferredWidth: 285
                    Layout.fillHeight: true
                    radius: 16
                    color: panelColor
                    border.color: borderColor

                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 18
                        spacing: 16

                        RowLayout {
                            Layout.fillWidth: true

                            Text {
                                text: "History"
                                color: foregroundColor
                                font.pixelSize: 17
                                font.bold: true
                            }

                            Item {
                                Layout.fillWidth: true
                            }

                            Button {
                                text: "Clear"
                                flat: true
                                onClicked: backend.clearHistory()

                                contentItem: Text {
                                    text: parent.text
                                    color: accentColor
                                    font.pixelSize: 11
                                }
                            }
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            height: 1
                            color: borderColor
                        }

                        ListView {
                            Layout.fillWidth: true
                            Layout.fillHeight: true
                            clip: true
                            spacing: 10

                            model: backend.history

                            delegate: Rectangle {
                                width: ListView.view.width
                                height: 76
                                radius: 9
                                color: secondaryColor

                                ColumnLayout {
                                    anchors.fill: parent
                                    anchors.margins: 12
                                    spacing: 7

                                    Text {
                                        Layout.fillWidth: true
                                        text: modelData.expression
                                        color: mutedColor
                                        font.pixelSize: 11
                                        elide: Text.ElideRight
                                    }

                                    Text {
                                        Layout.fillWidth: true
                                        text: "= " + modelData.result
                                        color: foregroundColor
                                        font.pixelSize: 16
                                        font.bold: true
                                        elide: Text.ElideRight
                                    }
                                }

                                MouseArea {
                                    anchors.fill: parent
                                    onClicked: {
                                        window.expression = modelData.expression
                                        inputField.text = window.expression
                                        resultLabel.text = modelData.result
                                    }
                                }
                            }

                            Text {
                                anchors.centerIn: parent
                                visible: backend.history.length === 0
                                text: "No calculations yet"
                                color: mutedColor
                                font.pixelSize: 12
                            }
                        }

                        Rectangle {
                            Layout.fillWidth: true
                            height: 1
                            color: borderColor
                        }

                        Text {
                            text: "Calculation history is stored for this session."
                            color: mutedColor
                            font.pixelSize: 10
                            wrapMode: Text.Wrap
                            Layout.fillWidth: true
                        }
                    }
                }
            }
        }
    }
}
