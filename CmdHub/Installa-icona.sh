#!/bin/sh
# Esegui UNA volta su ogni PC: rende cliccabile l'icona CmdHub.desktop
cd "$(dirname "$(readlink -f "$0")")" || exit 1
D="$(pwd)"
sed -i "s|^Icon=.*|Icon=$D/icon.svg|" CmdHub.desktop
chmod +x CmdHub.desktop avvia.sh cmdhub.py 2>/dev/null
gio set CmdHub.desktop metadata::trusted true 2>/dev/null
gio set CmdHub.desktop metadata::custom-icon "file://$D/icon.svg" 2>/dev/null
echo "Fatto! Ora fai doppio clic su CmdHub.desktop"
