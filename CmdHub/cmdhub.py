#!/usr/bin/env python3
"""CmdHub - tutti i comandi per ogni configurazione. GNOME / Cinnamon / Kali (GTK3)."""
import gi
gi.require_version("Gtk", "3.0")
from gi.repository import Gtk, Gdk, GLib

DATA = {
 "🔐  SSH": [
  ("Installa il server SSH", "sudo apt update && sudo apt install -y openssh-server"),
  ("Avvia e abilita all'avvio", "sudo systemctl enable --now ssh"),
  ("Controlla lo stato", "sudo systemctl status ssh"),
  ("Genera una chiave ed25519", 'ssh-keygen -t ed25519 -C "mia@email"'),
  ("Copia la chiave sul server", "ssh-copy-id utente@IP_SERVER"),
  ("Connettiti", "ssh utente@IP_SERVER -p 22"),
  ("Modifica la configurazione", "sudo nano /etc/ssh/sshd_config"),
  ("Disabilita password / root (in sshd_config)", "PasswordAuthentication no\nPermitRootLogin no"),
  ("Riavvia dopo le modifiche", "sudo systemctl restart ssh"),
  ("Copia file via SCP", "scp file.txt utente@IP:/percorso/"),
 ],
 "🌐  Rete": [
  ("Mostra indirizzi IP", "ip -c a"),
  ("Mostra la tabella di routing", "ip route"),
  ("Elenca le connessioni NetworkManager", "nmcli connection show"),
  ("Connetti a una rete Wi-Fi", 'nmcli device wifi connect "SSID" password "PASSWORD"'),
  ("IP statico con nmcli", 'nmcli con mod "NOME" ipv4.method manual ipv4.addresses 192.168.1.50/24 ipv4.gateway 192.168.1.1 ipv4.dns 1.1.1.1'),
  ("Porte in ascolto", "sudo ss -tulpn"),
  ("Test connettività", "ping -c 4 1.1.1.1"),
  ("Cambia hostname", "sudo hostnamectl set-hostname NUOVO_NOME"),
  ("Riavvia NetworkManager", "sudo systemctl restart NetworkManager"),
 ],
 "🧱  Firewall UFW": [
  ("Installa UFW", "sudo apt install -y ufw"),
  ("Policy di default", "sudo ufw default deny incoming\nsudo ufw default allow outgoing"),
  ("Consenti SSH", "sudo ufw allow ssh"),
  ("Consenti HTTP/HTTPS", "sudo ufw allow 80,443/tcp"),
  ("Consenti da un solo IP", "sudo ufw allow from 192.168.1.10 to any port 22"),
  ("Attiva il firewall", "sudo ufw enable"),
  ("Stato e regole numerate", "sudo ufw status numbered"),
  ("Elimina una regola", "sudo ufw delete NUMERO"),
 ],
 "👤  Utenti e permessi": [
  ("Crea un utente", "sudo adduser nomeutente"),
  ("Aggiungi a sudo", "sudo usermod -aG sudo nomeutente"),
  ("Cambia password", "sudo passwd nomeutente"),
  ("Elimina utente con home", "sudo deluser --remove-home nomeutente"),
  ("Cambia proprietario", "sudo chown -R utente:gruppo /percorso"),
  ("Cambia permessi", "chmod 755 file\nchmod 600 ~/.ssh/id_ed25519"),
  ("Gruppi di un utente", "groups nomeutente"),
 ],
 "📦  Pacchetti APT": [
  ("Aggiorna tutto il sistema", "sudo apt update && sudo apt full-upgrade -y"),
  ("Installa un pacchetto", "sudo apt install -y NOME"),
  ("Cerca un pacchetto", "apt search PAROLA"),
  ("Rimuovi pacchetto e config", "sudo apt purge NOME && sudo apt autoremove -y"),
  ("Pulisci la cache", "sudo apt clean"),
  ("Installa un .deb", "sudo apt install ./pacchetto.deb"),
  ("Flatpak: installa e aggiungi Flathub", "sudo apt install -y flatpak\nflatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo"),
 ],
 "⚙️  Servizi systemd": [
  ("Avvia / ferma / riavvia", "sudo systemctl start|stop|restart NOME"),
  ("Abilita all'avvio", "sudo systemctl enable NOME"),
  ("Disabilita all'avvio", "sudo systemctl disable NOME"),
  ("Stato di un servizio", "systemctl status NOME"),
  ("Servizi falliti", "systemctl --failed"),
  ("Log di un servizio (live)", "journalctl -u NOME -f"),
  ("Ricarica i file unit", "sudo systemctl daemon-reload"),
 ],
 "💾  Dischi e mount": [
  ("Elenca dischi", "lsblk -f"),
  ("Spazio usato", "df -h"),
  ("Dimensione cartelle", "du -sh * | sort -h"),
  ("Monta una partizione", "sudo mount /dev/sdb1 /mnt"),
  ("Smonta", "sudo umount /mnt"),
  ("UUID per fstab", "sudo blkid"),
  ("Modifica fstab", "sudo nano /etc/fstab"),
  ("Formatta in ext4 (ATTENZIONE)", "sudo mkfs.ext4 /dev/sdXN"),
 ],
 "🐙  Git": [
  ("Configura identità", 'git config --global user.name "Nome"\ngit config --global user.email "mail@esempio.it"'),
  ("Clona un repository", "git clone URL"),
  ("Stato, add, commit", 'git status\ngit add .\ngit commit -m "messaggio"'),
  ("Push / Pull", "git push origin main\ngit pull origin main"),
  ("Nuovo branch", "git checkout -b nuovo-branch"),
  ("Log compatto", "git log --oneline --graph --decorate"),
  ("Annulla ultimo commit (tieni modifiche)", "git reset --soft HEAD~1"),
 ],
 "🐳  Docker": [
  ("Installa Docker", "sudo apt install -y docker.io docker-compose"),
  ("Usa Docker senza sudo", "sudo usermod -aG docker $USER && newgrp docker"),
  ("Avvia all'avvio", "sudo systemctl enable --now docker"),
  ("Container attivi / tutti", "docker ps\ndocker ps -a"),
  ("Esegui un container", "docker run -d --name web -p 8080:80 nginx"),
  ("Log e shell nel container", "docker logs -f web\ndocker exec -it web bash"),
  ("Pulizia totale", "docker system prune -a"),
  ("Avvia stack compose", "docker compose up -d"),
 ],
 "🌍  Web server": [
  ("Installa Nginx", "sudo apt install -y nginx"),
  ("Installa Apache", "sudo apt install -y apache2"),
  ("Testa la configurazione Nginx", "sudo nginx -t"),
  ("Ricarica Nginx", "sudo systemctl reload nginx"),
  ("Abilita un sito Nginx", "sudo ln -s /etc/nginx/sites-available/sito /etc/nginx/sites-enabled/"),
  ("Certificato HTTPS Let's Encrypt", "sudo apt install -y certbot python3-certbot-nginx\nsudo certbot --nginx -d esempio.it"),
 ],
 "🗂️  Samba": [
  ("Installa Samba", "sudo apt install -y samba"),
  ("Crea utente Samba", "sudo smbpasswd -a nomeutente"),
  ("Modifica la configurazione", "sudo nano /etc/samba/smb.conf"),
  ("Esempio di condivisione", "[Condivisa]\n   path = /srv/condivisa\n   read only = no\n   valid users = nomeutente"),
  ("Verifica e riavvia", "testparm\nsudo systemctl restart smbd"),
 ],
 "⏰  Cron": [
  ("Modifica il crontab", "crontab -e"),
  ("Elenca i job", "crontab -l"),
  ("Ogni giorno alle 03:30", "30 3 * * * /percorso/script.sh"),
  ("Ogni 5 minuti", "*/5 * * * * /percorso/script.sh"),
  ("All'avvio del sistema", "@reboot /percorso/script.sh"),
 ],
 "🛡️  Kali / Pentest": [
  ("Aggiorna Kali", "sudo apt update && sudo apt full-upgrade -y"),
  ("Installa tutti i tool", "sudo apt install -y kali-linux-large"),
  ("Scansione nmap veloce", "nmap -sV -T4 192.168.1.0/24"),
  ("Scansione completa", "nmap -p- -A -T4 IP_TARGET"),
  ("Avvia database Metasploit", "sudo msfdb init && msfconsole"),
  ("Cambia MAC address", "sudo ip link set eth0 down\nsudo macchanger -r eth0\nsudo ip link set eth0 up"),
  ("Interfaccia Wi-Fi in monitor mode", "sudo airmon-ng start wlan0"),
  ("Usa solo su sistemi di tua proprietà o autorizzati", "# Test non autorizzati sono illegali"),
 ],
 "🖥️  Desktop (GNOME/Cinnamon)": [
  ("Tema scuro GNOME", "gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'"),
  ("Tema GTK in Cinnamon", "gsettings set org.cinnamon.desktop.interface gtk-theme 'Mint-Y-Dark'"),
  ("Riavvia Cinnamon", "cinnamon --replace &"),
  ("Estensioni GNOME", "sudo apt install -y gnome-shell-extension-manager"),
  ("Layout tastiera italiano", "setxkbmap it"),
  ("Info di sistema", "uname -a && lsb_release -a"),
 ],
}

CSS = b"""
window { background: #0d0f1a; }
headerbar { background: #12152a; border-bottom: 1px solid #262b4d; color: #e8eaff; }
headerbar entry { background: #1b1f3b; color: #e8eaff; border-radius: 10px; border: 1px solid #323868; min-width: 320px; }
.side { background: #12152a; border-right: 1px solid #262b4d; }
.side row { padding: 11px 16px; margin: 3px 10px; border-radius: 10px; color: #a9afd8; font-weight: 600; }
.side row:hover { background: #1b1f3b; }
.side row:selected { background: linear-gradient(90deg, #6c4dff, #00c2ff); color: white; }
.title { font-size: 26px; font-weight: 800; color: #ffffff; }
.sub { color: #7c83b5; }
.card { background: #171b34; border: 1px solid #2a3060; border-radius: 14px; padding: 14px 16px; }
.card:hover { border-color: #6c4dff; }
.desc { color: #c9cdf5; font-weight: 700; }
.cmd { font-family: monospace; font-size: 12px; color: #6ef2c4; background: #0a0c18;
       border-radius: 8px; padding: 9px 12px; }
.copy { background: linear-gradient(90deg, #6c4dff, #00c2ff); color: white; border: none;
        border-radius: 9px; padding: 6px 14px; font-weight: 700; }
.copy:hover { opacity: .85; }
.all { background: #1b1f3b; color: #00c2ff; border: 1px solid #323868; border-radius: 10px; padding: 7px 16px; font-weight: 700; }
.toast { color: #6ef2c4; font-weight: 700; }
scrolledwindow, viewport { background: transparent; }
"""


class CmdHub(Gtk.Window):
    def __init__(self):
        super().__init__(title="CmdHub")
        self.set_default_size(1100, 700)
        self.keys = list(DATA)
        self.current = self.keys[0]
        self.clip = Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD)

        bar = Gtk.HeaderBar(show_close_button=True, title="⚡ CmdHub")
        self.search = Gtk.SearchEntry(placeholder_text="Cerca un comando in tutte le categorie…")
        self.search.connect("search-changed", self.on_search)
        bar.set_custom_title(self.search)
        self.set_titlebar(bar)

        root = Gtk.Box()
        self.add(root)

        self.side = Gtk.ListBox()
        self.side.get_style_context().add_class("side")
        for k in self.keys:
            self.side.add(Gtk.Label(label=k, xalign=0))
        self.side.connect("row-selected", self.on_cat)
        sw = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER, min_content_width=270)
        sw.get_style_context().add_class("side")
        sw.add(self.side)
        root.pack_start(sw, False, False, 0)

        right = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
        right.set_border_width(22)
        root.pack_start(right, True, True, 0)

        top = Gtk.Box(spacing=10)
        tb = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.title = Gtk.Label(xalign=0)
        self.title.get_style_context().add_class("title")
        self.sub = Gtk.Label(xalign=0)
        self.sub.get_style_context().add_class("sub")
        tb.pack_start(self.title, False, False, 0)
        tb.pack_start(self.sub, False, False, 0)
        top.pack_start(tb, True, True, 0)
        self.toast = Gtk.Label()
        self.toast.get_style_context().add_class("toast")
        top.pack_start(self.toast, False, False, 6)
        allb = Gtk.Button(label="📋 Copia tutto")
        allb.get_style_context().add_class("all")
        allb.connect("clicked", self.copy_all)
        top.pack_end(allb, False, False, 0)
        right.pack_start(top, False, False, 0)

        self.list = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        sc = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER)
        sc.add(self.list)
        right.pack_start(sc, True, True, 0)

        self.side.select_row(self.side.get_row_at_index(0))

    def show_items(self, title, sub, items):
        self.items = items
        self.title.set_text(title)
        self.sub.set_text(sub)
        for c in self.list.get_children():
            self.list.remove(c)
        for desc, cmd in items:
            card = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8)
            card.get_style_context().add_class("card")
            d = Gtk.Label(label=desc, xalign=0, wrap=True)
            d.get_style_context().add_class("desc")
            row = Gtk.Box(spacing=10)
            c = Gtk.Label(label=cmd, xalign=0, selectable=True, wrap=True)
            c.get_style_context().add_class("cmd")
            b = Gtk.Button(label="Copia", valign=Gtk.Align.START)
            b.get_style_context().add_class("copy")
            b.connect("clicked", lambda _b, t=cmd: self.copy(t))
            row.pack_start(c, True, True, 0)
            row.pack_end(b, False, False, 0)
            card.pack_start(d, False, False, 0)
            card.pack_start(row, False, False, 0)
            self.list.pack_start(card, False, False, 0)
        self.list.show_all()

    def on_cat(self, _lb, row):
        if row is None:
            return
        self.current = self.keys[row.get_index()]
        items = DATA[self.current]
        self.show_items(self.current.strip(), f"{len(items)} comandi", items)

    def on_search(self, entry):
        q = entry.get_text().strip().lower()
        if not q:
            self.side.emit("row-selected", self.side.get_selected_row())
            return
        res = [(f"[{k.strip()}] {d}", c) for k, v in DATA.items()
               for d, c in v if q in d.lower() or q in c.lower() or q in k.lower()]
        self.show_items("🔎 Risultati", f"{len(res)} trovati per “{q}”", res)

    def copy(self, text):
        self.clip.set_text(text, -1)
        self.toast.set_text("✔ Copiato!")
        GLib.timeout_add(1500, lambda: self.toast.set_text("") or False)

    def copy_all(self, _b):
        self.copy("\n".join(f"# {d}\n{c}\n" for d, c in self.items))


if __name__ == "__main__":
    prov = Gtk.CssProvider()
    prov.load_from_data(CSS)
    Gtk.StyleContext.add_provider_for_screen(
        Gdk.Screen.get_default(), prov, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    w = CmdHub()
    w.connect("destroy", Gtk.main_quit)
    w.show_all()
    Gtk.main()
