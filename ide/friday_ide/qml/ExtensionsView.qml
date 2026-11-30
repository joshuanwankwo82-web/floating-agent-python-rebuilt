import QtQuick
import QtQuick.Layouts

// EXTENSIONS: Friday has no extension installer; examples only (as before).
Item {
    ColumnLayout {
        x: 16
        width: parent.width - 32
        spacing: 8
        Item { height: 4 }
        Text { text: "Extensions are not connected."; color: ide.colors.fg; font.pixelSize: 14; font.bold: true }
        Text {
            Layout.fillWidth: true
            text: "Friday does not have an extension installer. These are examples, not installed features. Language support, run, debug and Git are built in."
            color: ide.colors.fg_dim; font.pixelSize: 12; wrapMode: Text.WordWrap
            Layout.bottomMargin: 8
        }
        Repeater {
            model: [["Python", "Microsoft"], ["Pylance", "Microsoft"], ["Jupyter", "Microsoft"], ["Prettier", "Prettier"], ["GitLens", "GitKraken"]]
            delegate: Rectangle {
                required property var modelData
                Layout.fillWidth: true
                height: 50
                radius: 10
                color: ide.colors.input
                Column {
                    anchors.verticalCenter: parent.verticalCenter
                    x: 11
                    spacing: 2
                    Text { text: modelData[0]; color: ide.colors.fg; font.pixelSize: 12 }
                    Text { text: modelData[1] + " · Example"; color: ide.colors.fg_faint; font.pixelSize: 10 }
                }
            }
        }
    }
}
