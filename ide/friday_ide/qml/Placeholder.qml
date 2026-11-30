import QtQuick

// Temporary body for a view that a later rewrite phase fills in.
Item {
    property string text: ""
    Text {
        anchors.fill: parent
        anchors.margins: 16
        text: parent.text
        color: ide.colors.fg_faint
        font.pixelSize: 12
        wrapMode: Text.WordWrap
    }
}
