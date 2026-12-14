[README.md](https://github.com/user-attachments/files/36296122/README.md)
# SSH Command and Morehttps://paypal.me/nessuno186folgore

Tutti i comandi SSH, e non solo, raccolti in un posto solo e spiegati in modo semplice.

**SSH Command and More** è pensata per studenti e per chi muove i primi passi nell'informatica e nella sicurezza informatica. Invece di cercare i comandi in giro per il web, li trovi raggruppati per argomento, ognuno con una spiegazione chiara e un esempio pronto da copiare.

## A chi serve

- Studenti di informatica, reti e cybersecurity
- Chi si avvicina per la prima volta al terminale e ai server remoti
- Chi vuole un promemoria rapido dei comandi più usati

## Cosa trovi dentro

I comandi sono organizzati per categoria.

| Categoria | Cosa contiene |
|---|---|
| **Connessione** | Accesso a un server, porte personalizzate, opzioni utili |
| **Chiavi SSH** | Creazione, copia sul server e gestione delle chiavi |
| **Trasferimento file** | `scp`, `sftp`, `rsync` |
| **Tunnel e port forwarding** | Tunnel locali, remoti e proxy dinamico |
| **Configurazione** | Il file `~/.ssh/config` e le scorciatoie per i server |
| **Sicurezza** | Buone pratiche per proteggere l'accesso SSH |
| **E non solo** | Comandi di rete e di sistema utili per lo studio |

## Esempi

```bash
# Connessione a un server
ssh utente@indirizzo-server

# Connessione su una porta diversa
ssh -p 2222 utente@indirizzo-server

# Creare una coppia di chiavi
ssh-keygen -t ed25519

# Copiare la chiave pubblica sul server
ssh-copy-id utente@indirizzo-server

# Copiare un file sul server
scp file.txt utente@indirizzo-server:/percorso/

# Sincronizzare una cartella
rsync -avz cartella/ utente@indirizzo-server:/percorso/

# Tunnel locale: la porta 8080 del tuo PC punta alla porta 80 del server
ssh -L 8080:localhost:80 utente@indirizzo-server
```

## Installazione

> Completa questa sezione in base a come è fatta la tua app.

```bash
git clone https://github.com/TUO-UTENTE/ssh-command-and-more.git
cd ssh-command-and-more
```

## Come si usa

> Descrivi qui come avviare l'app e come cercare o scegliere i comandi.

## Uso responsabile

Questo progetto ha scopo **didattico**. Usa i comandi solo su computer, server e reti di tua proprietà o per i quali hai un'autorizzazione esplicita. Accedere a sistemi altrui senza permesso è illegale.

## Come contribuire

I contributi sono benvenuti.

1. Fai un fork del progetto
2. Crea un ramo per la tua modifica: `git checkout -b nuova-funzione`
3. Salva le modifiche: `git commit -m "Aggiunta nuova funzione"`
4. Invia il ramo: `git push origin nuova-funzione`
5. Apri una Pull Request

Hai trovato un errore o vuoi proporre un comando da aggiungere? Apri una *Issue*.

## Licenza

Scegli una licenza, per esempio MIT, e indicala qui.

## Autore

Alessandro Prandini https://paypal.me/nessuno186folgore
