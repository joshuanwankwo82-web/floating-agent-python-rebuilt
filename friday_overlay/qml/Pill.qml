// One minimized-panel pill: a thin connector up to the circle (or the
// pill above), then the pill -- status dot, name, restore chevron.
// Animates in (connector grows, pill drops and settles), slides when
// the stack reflows, and folds back up into the circle when restored.
import QtQuick

Item {
    id: pill
    objectName: "pillItem_" + pillId
    required property string pillId
    required property string label
    required property string status
    required property color tint
    required property int slot
    required property bool closing
    required property int groupCount

    readonly property int lineLen: stack.lineLen
    readonly property int pillW: stack.pillW
    readonly property int pillH: stack.pillH
    readonly property int step: stack.step
    readonly property int dragFollowDuration: 110 + slot * 65

    width: stack.width
    height: lineLen + pillH + 4
    property real dragX: 0
    property real dragY: 0
    property real slotY: slot * step
    x: dragX
    y: slotY + dragY
    Behavior on slotY { NumberAnimation { duration: 260; easing.type: Easing.OutCubic } }

    ParallelAnimation {
        id: dragFollow
        NumberAnimation { target: pill; property: "dragX"; to: 0; duration: pill.dragFollowDuration; easing.type: Easing.OutCubic }
        NumberAnimation { target: pill; property: "dragY"; to: 0; duration: pill.dragFollowDuration; easing.type: Easing.OutCubic }
    }
    Connections {
        target: pills
        function onDragFollow(dx, dy) {
            dragFollow.stop()
            pill.dragX -= dx
            pill.dragY -= dy
            dragFollow.start()
        }
        function onDragFollowReset() {
            dragFollow.stop()
            pill.dragX = 0
            pill.dragY = 0
        }
    }

    // status colours come from the IDE theme (friday_overlay.pills.status_color);
    // body/text colours from Friday's theme (pillTheme: grey/black/white)
    readonly property bool plain: status === "normal" || !status
    readonly property color statusColor: plain ? pillTheme.idle_dot : tint
    readonly property color outline: plain ? pillTheme.edge : tint
    readonly property color lineColor: pillTheme.line
    readonly property bool busy: status === "working" || status === "waiting"
    // the restore chevron sits on the side facing the middle of the screen:
    // left (and pointing left) while Friday's circle is on the right half
    readonly property bool arrowLeft: pills.onRight

    // ---- enter / leave --------------------------------------------------------
    property real shown: 0          // 0 -> 1 on appear, back to 0 when closing
    Component.onCompleted: appear.start()
    NumberAnimation {
        id: appear
        target: pill; property: "shown"; to: 1
        duration: 380; easing.type: Easing.OutBack; easing.overshoot: 1.4
    }
    onClosingChanged: if (closing) { appear.stop(); vanish.start() }
    SequentialAnimation {
        id: vanish
        NumberAnimation { target: pill; property: "shown"; to: 0; duration: 220; easing.type: Easing.InCubic }
        ScriptAction { script: stack.pillGone(pill.pillId) }
    }

    // ---- connector ------------------------------------------------------------
    Rectangle {
        // from the circle's centre for the top pill (the stack may be slid
        // in from a screen edge), from the pill above for the rest
        x: Math.round(parent.width / 2) + (pill.slot === 0 ? pills.lineOffset : 0)
        width: 1
        height: pill.lineLen * Math.min(1, Math.max(0, pill.shown * 1.4))
        color: Qt.rgba(pill.lineColor.r, pill.lineColor.g, pill.lineColor.b, pillTheme.line_alpha)
        Behavior on color { ColorAnimation { duration: 260 } }
    }

    // ---- the pill -------------------------------------------------------------
    Item {
        id: body
        x: (parent.width - pill.pillW) / 2
        y: pill.lineLen + 1 - (1 - pill.shown) * 10
        width: pill.pillW
        height: pill.pillH
        opacity: Math.min(1, Math.max(0, pill.shown))
        scale: (0.82 + 0.18 * pill.shown) * (mouse.pressed ? 0.96 : (mouse.containsMouse ? 1.03 : 1.0))
        Behavior on scale { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }

        Rectangle {                                   // drop shadow
            anchors.fill: parent
            anchors.topMargin: 2
            anchors.bottomMargin: -2
            radius: height / 2
            color: Qt.rgba(0, 0, 0, pillTheme.shadow_alpha)
        }
        Rectangle {
            id: face
            anchors.fill: parent
            radius: height / 2
            color: mouse.containsMouse ? pillTheme.fill_hover : pillTheme.fill
            border.width: 1
            border.color: pill.outline
            Behavior on color { ColorAnimation { duration: 200 } }
            Behavior on border.color { ColorAnimation { duration: 260 } }

            Rectangle {                               // top sheen
                x: parent.radius / 2; y: 1
                width: parent.width - parent.radius
                height: parent.height / 2 - 1
                radius: height / 2
                color: Qt.rgba(1, 1, 1, pillTheme.sheen_alpha)
            }

            // status dot, with a soft pulse while the panel is busy
            Item {
                id: dotBox
                x: pill.arrowLeft ? 9 + chevron.width + 6 : 9
                anchors.verticalCenter: parent.verticalCenter
                width: 6; height: 6
                Rectangle {
                    anchors.centerIn: parent
                    width: 6 + dotPulse.grow * 8; height: width; radius: width / 2
                    color: pill.statusColor
                    opacity: pill.busy ? 0.45 * (1 - dotPulse.grow) : 0
                    Item {
                        id: dotPulse
                        property real grow: 0
                        SequentialAnimation on grow {
                            running: pill.busy
                            loops: Animation.Infinite
                            NumberAnimation { from: 0; to: 1; duration: 1100; easing.type: Easing.OutCubic }
                            PauseAnimation { duration: 250 }
                        }
                    }
                }
                Rectangle {
                    anchors.fill: parent; radius: 3
                    color: pill.statusColor
                    Behavior on color { ColorAnimation { duration: 260 } }
                }
            }

            Text {
                id: name
                x: dotBox.x + dotBox.width + 7
                width: (pill.arrowLeft ? parent.width - 9 : chevron.x - 4) - x
                anchors.verticalCenter: parent.verticalCenter
                text: pill.label
                color: pillTheme.text
                Behavior on color { ColorAnimation { duration: 200 } }
                font.pixelSize: 11
                font.weight: Font.DemiBold
                font.family: Qt.platform.os === "windows" ? "Segoe UI" : font.family
                elide: Text.ElideRight
            }

            Text {                                    // restore affordance
                id: chevron
                // nudges outward, the way it points, while hovered
                readonly property int nudge: mouse.containsMouse ? 2 : 0
                x: pill.arrowLeft ? 9 - nudge : parent.width - width - 9 + nudge
                anchors.verticalCenter: parent.verticalCenter
                anchors.verticalCenterOffset: -1
                text: pill.arrowLeft ? "\u2039" : "\u203a"
                font.pixelSize: 15
                font.weight: Font.Bold
                color: mouse.containsMouse ? pillTheme.chevron_hover : pillTheme.chevron
                Behavior on x { NumberAnimation { duration: 140; easing.type: Easing.OutCubic } }
                Behavior on color { ColorAnimation { duration: 140 } }
            }
        }

        MouseArea {
            id: mouse
            anchors.fill: parent
            hoverEnabled: true
            enabled: !pill.closing
            cursorShape: Qt.PointingHandCursor
            onEntered: { pills.hover(pill.pillId, true); stack.pillHovered(pill, true) }
            onExited: { pills.hover(pill.pillId, false); stack.pillHovered(pill, false) }
            onClicked: pills.activate(pill.pillId)
        }
    }
}
