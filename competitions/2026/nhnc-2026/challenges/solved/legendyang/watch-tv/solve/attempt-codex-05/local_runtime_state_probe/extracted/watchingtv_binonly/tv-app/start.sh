#!/bin/bash
set -e

rm -f /tmp/.X99-lock /tmp/.X11-unix/X99

Xvfb :99 -screen 0 1920x1080x24 &
sleep 1

x11vnc -display :99 -forever -nopw -quiet &
mkdir -p /tmp/novnc
/usr/share/novnc/utils/novnc_proxy \
    --vnc localhost:5900 \
    --listen 6080 \
    --web /usr/share/novnc &
sleep 2

echo "=== TV-APP ready ==="
echo "VNC:    http://localhost:6080/vnc.html"
echo "DISPLAY: :99"

cd /app
export QML_IMPORT_PATH=/tmp/tv-app-extract/PySide6/Qt/qml
export QML2_IMPORT_PATH=/tmp/tv-app-extract/PySide6/Qt/qml
export QT_PLUGIN_PATH=/tmp/tv-app-extract/PySide6/Qt/plugins
exec /app/tv-app
