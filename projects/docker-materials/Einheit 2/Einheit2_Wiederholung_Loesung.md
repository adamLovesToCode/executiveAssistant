# Lösung – Wiederholung Einheit 2: Docker Images & Container

---

## Teil A – Multiple Choice

| # | Antwort | Begründung |
|---|---|---|
| **1** | **c)** | Image = Vorlage (Klasse), Container = Instanz (Objekt). Aus einem Image können beliebig viele Container instanziiert werden. |
| **2** | **b)** | Ein Image besteht aus mehreren übereinanderliegenden, **read-only** Layern – wie eine Torte mit mehreren Böden. |
| **3** | **b)** | Identische Layer werden nur einmal gespeichert. Im Folienbeispiel: 255 MB statt 355 MB → ca. 28 % Ersparnis. |
| **4** | **b)** | `:latest` ist der **Standard-Tag**, der automatisch verwendet wird, wenn kein Tag angegeben wird – aber **nicht** garantiert die neueste Version. |
| **5** | **b)** | `:latest` kann sich ändern: heute zeigt es auf v1.24, morgen auf v1.26. Das macht Builds nicht reproduzierbar und kann unerwartet etwas kaputt machen. |
| **6** | **b)** | Alpine basiert auf Alpine Linux (~5 MB), kann aber Inkompatibilitäten haben (z. B. NumPy/Pandas in Python). |
| **7** | **b)** | `-d` (Detached) = Container läuft im Hintergrund, Terminal ist sofort wieder frei. |
| **8** | **b)** | Format ist immer `Host:Container` – also `-p <port-auf-eurem-rechner>:<port-im-container>`. |
| **9** | **c)** | `--rm` löscht den Container automatisch nach dem Beenden. Ideal für einmalige Befehle und Tests. |
| **10** | **a)** | `stop` ist graceful (SIGTERM, dann nach 10 s SIGKILL), `kill` schickt sofort SIGKILL. |

---

## Teil B – Lückentext

| # | Lösung | Anmerkung |
|---|---|---|
| 1 | **Image** | Bauplan / Vorlage |
| 2 | **Container** | Instanzen |
| 3 | **Layern** (Schichten) | übereinanderliegend |
| 4 | **read-only** (schreibgeschützt / unveränderlich) | nach Bau nicht mehr änderbar |
| 5 | **Layer-Sharing** | spart Speicherplatz |
| 6 | **`:latest`** | Standard-Tag |
| 7 | **spezifische** (feste / explizite) | z. B. `nginx:1.24` |
| 8 | **Slim** | guter Kompromiss für Produktion |
| 9 | **Alpine** | minimal, mögliche Kompatibilitätsprobleme |
| 10 | **`-d`** (Detached) | Hintergrund |
| 11 | **`-it`** (Interactive + TTY) | für Shell-Zugriff |
| 12 | **`-p`** (Port-Mapping) | Host:Container |
| 13 | **Docker Hub** | hub.docker.com |
| 14 | **Sicherheit** (bzw. Qualität / Vertrauenswürdigkeit) | Community-Images variieren stark |

---

## Teil C – Befehle

**C1. Nginx im Hintergrund mit Port-Mapping starten**

```bash
docker container run -d --name mein-web -p 8080:80 nginx
```

Erläuterung:
- `-d` → Detached, läuft im Hintergrund
- `--name mein-web` → expliziter Container-Name
- `-p 8080:80` → Host-Port 8080 wird auf Container-Port 80 gemappt

> Kurzform `docker run -d --name mein-web -p 8080:80 nginx` ist ebenfalls korrekt.

---

**C2. Interaktive Bash-Shell im laufenden Container öffnen**

```bash
docker container exec -it mein-web bash
```

Erläuterung:
- `exec` → führt einen Befehl in einem **bereits laufenden** Container aus
- `-i` → Interactive (STDIN bleibt offen)
- `-t` → TTY (Terminal)
- Verlassen mit `exit`

---

**C3. Logs live verfolgen**

```bash
docker container logs -f mein-web
```

Erläuterung:
- `-f` → Follow-Modus, neue Log-Einträge werden live angehängt
- Beenden mit `Ctrl+C`

---

**C4. Alle gestoppten Container löschen**

```bash
docker container prune
```

Erläuterung:
- Fragt zur Sicherheit `y/n` ab
- Entfernt **alle** gestoppten Container auf einmal
- Laufende Container bleiben unangetastet

---

## Bewertungsraster (Vorschlag)

| Teil | Punkte |
|---|---|
| A – Multiple Choice (10 × 1 P) | 10 |
| B – Lückentext (14 × 1 P) | 14 |
| C – Befehle (4 × 2 P) | 8 |
| **Gesamt** | **32** |
