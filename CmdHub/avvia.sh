#!/bin/sh
cd "$(dirname "$(readlink -f "$0")")" || exit 1
if ! python3 -c "import gi; gi.require_version('Gtk','3.0')" 2>/dev/null; then
  MSG="Mancano le librerie GTK. Esegui: sudo apt install -y python3-gi gir1.2-gtk-3.0"
  zenity --error --text="$MSG" 2>/dev/null || echo "$MSG"
  exit 1
fi
exec python3 cmdhub.py
