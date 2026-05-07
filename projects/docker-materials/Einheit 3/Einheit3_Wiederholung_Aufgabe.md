# Wiederholung – Einheit 3: Dockerfiles & eigene Images

**Bearbeitungszeit:** ca. 25–30 Minuten
**Hilfsmittel:** keine (Foliensatz nur, wenn ihr nicht weiterkommt)

---

## Teil A – Multiple Choice

> Pro Frage ist **eine** Antwort korrekt, sofern nicht anders vermerkt.

---

**1. Was ist ein Dockerfile?**

- [ ] a) Eine Binärdatei, die Docker direkt ausführt.
- [ ] b) Eine einfache Textdatei mit Anweisungen, wie ein Image gebaut werden soll – vergleichbar mit einem Kochrezept.
- [ ] c) Ein Konfigurationsformat speziell für Docker Hub, das nur online funktioniert.
- [ ] d) Ein laufender Container, der Befehle entgegennimmt.

---

**2. In welcher Reihenfolge werden die Anweisungen in einem Dockerfile ausgeführt?**

- [ ] a) Zufällig – Docker entscheidet zur Laufzeit.
- [ ] b) Von unten nach oben.
- [ ] c) Von oben nach unten, Zeile für Zeile.
- [ ] d) Parallel, alle gleichzeitig.

---

**3. Welche Aussage über Anweisungen und Layer ist korrekt?**

- [ ] a) Das gesamte Dockerfile erzeugt genau einen Layer.
- [ ] b) Nur `RUN`-Anweisungen erzeugen Layer.
- [ ] c) (Fast) jede Anweisung erzeugt einen eigenen Layer im resultierenden Image.
- [ ] d) Layer werden erst beim Container-Start erzeugt.

---

**4. Welche Anweisung muss in einem Dockerfile (in der Regel) als Erstes stehen?**

- [ ] a) `RUN`
- [ ] b) `FROM`
- [ ] c) `CMD`
- [ ] d) `WORKDIR`

---

**5. Wann werden `RUN`-Befehle ausgeführt?**

- [ ] a) Jedes Mal, wenn der Container gestartet wird.
- [ ] b) Beim Build des Images – also einmalig, während das Image gebaut wird.
- [ ] c) Nur, wenn man `docker exec` aufruft.
- [ ] d) Beide, sowohl beim Build als auch beim Container-Start.

---

**6. Wofür wird `WORKDIR` verwendet?**

- [ ] a) Es lädt das Arbeitsverzeichnis vom Host in den Container.
- [ ] b) Es setzt das Arbeitsverzeichnis im Image. Alle nachfolgenden Anweisungen (RUN, COPY, CMD) beziehen sich darauf. Existiert das Verzeichnis nicht, wird es automatisch erstellt.
- [ ] c) Es definiert, in welches Verzeichnis das fertige Image exportiert wird.
- [ ] d) Es legt fest, in welchem Verzeichnis Docker nach dem Dockerfile sucht.

---

**7. Welche Aussage zu `CMD` ist korrekt?**

- [ ] a) `CMD` definiert den Befehl, der beim Image-**Build** ausgeführt wird.
- [ ] b) Ein Dockerfile kann beliebig viele `CMD`-Anweisungen enthalten – alle werden nacheinander ausgeführt.
- [ ] c) `CMD` definiert den Hauptprozess (PID 1), der beim Container-**Start** ausgeführt wird. Wird dieser beendet, stoppt der Container.
- [ ] d) `CMD` und `RUN` sind funktional identisch.

---

**8. Was ist der Build-Kontext beim Befehl `docker image build -t myapp .`?**

- [ ] a) Der `.` steht für das aktuelle Verzeichnis – das ist der Build-Kontext, also alle Dateien, die Docker beim Build sehen darf.
- [ ] b) Der `.` ist ein Platzhalter und kann weggelassen werden.
- [ ] c) Der `.` referenziert das Root-Verzeichnis des Hosts (`/`).
- [ ] d) Der `.` startet den Build im interaktiven Modus.

---

**9. Warum verbindet man mehrere Shell-Befehle in einer `RUN`-Anweisung mit `&&`?**

- [ ] a) Weil Docker sonst Syntaxfehler wirft.
- [ ] b) Damit die Befehle parallel ausgeführt werden.
- [ ] c) Damit alle Befehle in einem einzigen Layer zusammengefasst werden – das hält das Image schlank und verhindert „Zwischenstände" als eigenständige Layer.
- [ ] d) Aus reinen Lesbarkeitsgründen – technisch macht es keinen Unterschied.

---

**10. Was bewirkt das Layer-Caching beim Image-Build?**

- [ ] a) Docker baut bei jedem Build alle Layer neu, das Caching ist nur für `pull` relevant.
- [ ] b) Docker erkennt unveränderte Anweisungen und nutzt das Ergebnis aus einem vorherigen Build wieder. Erst ab der ersten geänderten Zeile wird neu gebaut.
- [ ] c) Caching deaktiviert sich automatisch, sobald die `FROM`-Anweisung sich ändert – alle anderen Anweisungen werden trotzdem gecached.
- [ ] d) Der Cache wird nur beim Container-Start, nicht beim Build genutzt.

---

## Teil B – Lückentext

> Fülle die Lücken sinnvoll aus. Pro Lücke ist **ein** Begriff (oder eine kurze Phrase) gemeint.

Ein Dockerfile ist im Kern eine einfache **\*\*\*\***\_\_**\*\*\*\*** (1) mit Anweisungen, die festlegen, wie ein Image gebaut werden soll – man kann es sich wie ein **\*\*\*\***\_\_**\*\*\*\*** (2) vorstellen. Die Anweisungen werden von **\*\*\*\***\_\_**\*\*\*\*** (3) ausgeführt, und (fast) jede Anweisung erzeugt einen eigenen **\*\*\*\***\_\_**\*\*\*\*** (4) im resultierenden Image.

Die erste Anweisung in einem Dockerfile ist in der Regel **\*\*\*\***\_\_**\*\*\*\*** (5). Damit wird das **\*\*\*\***\_\_**\*\*\*\*** (6) festgelegt – also die Grundlage, auf der das Image aufgebaut wird (z. B. ein schlankes Python-Image).

Mit der Anweisung **\*\*\*\***\_\_**\*\*\*\*** (7) setzt man das Arbeitsverzeichnis im Image; existiert es nicht, wird es automatisch erstellt. Die Anweisung **\*\*\*\***\_\_**\*\*\*\*** (8) kopiert Dateien aus dem Build-Kontext ins Image. Mit der Anweisung **\*\*\*\***\_\_**\*\*\*\*** (9) führt man Befehle **beim Build** des Images aus – z. B. um Pakete zu installieren. Die Anweisung **\*\*\*\***\_\_**\*\*\*\*** (10) hingegen definiert den Hauptprozess, der **beim Start** des Containers ausgeführt wird.

Beim Befehl `docker image build -t myapp .` steht der Punkt am Ende für den **\*\*\*\***\_\_**\*\*\*\*** (11) – also das Verzeichnis, das Docker während des Builds sehen darf. Über die Option **\*\*\*\***\_\_**\*\*\*\*** (12) wird Name und Tag des Images vergeben.

Damit das Image möglichst schlank bleibt, fasst man verwandte Shell-Befehle innerhalb einer `RUN`-Anweisung mit dem Operator **\*\*\*\***\_\_**\*\*\*\*** (13) zusammen, sodass nur ein einziger Layer entsteht. Außerdem nutzt Docker beim Build einen **\*\*\*\***\_\_**\*\*\*\*** (14)-Mechanismus: unveränderte Anweisungen müssen nicht neu gebaut werden, was den Build deutlich beschleunigt.

---

## Teil C – Dockerfile-Analyse

> **Hinweis (vor Beginn lesen!)**
>
> _Für die, die eine Herausforderung suchen:_ Bevor du zum Multiple-Choice-Teil auf der nächsten Seite übergehst, versuche in **eigenen Worten** zu erläutern, was jede einzelne Zeile des Dockerfiles macht.
>
> _Die, die das alles vergessen haben:_ könnt ihr euch direkt am Multiple-Choice-Teil orientieren – die Antworten dort dienen als Hilfestellung.

---

### Das Dockerfile

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install -r requirements.txt
COPY app.py ./
CMD ["python", "app.py"]
```

> **Kontext:** Eine einfache Python-App. Im Projektordner liegen `app.py`, `requirements.txt` und das Dockerfile.

---

### Freitext (optional – für die Mutigen)

Erkläre in eigenen Worten, was jede Zeile macht:

**Zeile 1 – `FROM python:3.11-slim`**

---

---

**Zeile 2 – `WORKDIR /app`**

---

---

**Zeile 3 – `COPY requirements.txt ./`**

---

---

**Zeile 4 – `RUN pip install -r requirements.txt`**

---

---

**Zeile 5 – `COPY app.py ./`**

---

---

**Zeile 6 – `CMD ["python", "app.py"]`**

---

---

---

<div style="page-break-after: always;"></div>

> **— NEUE SEITE —**

## Teil C (Fortsetzung) – Multiple Choice zum Dockerfile

> Eine korrekte Antwort pro Frage. Diese Fragen beziehen sich auf das Dockerfile von der vorherigen Seite.

---

**C1. Was bewirkt `FROM python:3.11-slim`?**

- [ ] a) Es lädt die Datei `python:3.11-slim` aus dem Build-Kontext.
- [ ] b) Es legt das Basis-Image fest, auf dem das neue Image aufgebaut wird – hier ein schlankes Image mit vorinstalliertem Python 3.11.
- [ ] c) Es installiert Python 3.11 von Grund auf.
- [ ] d) Es definiert den Standardbefehl, der beim Container-Start ausgeführt wird.

---

**C2. Was bewirkt `WORKDIR /app`?**

- [ ] a) Es kopiert das Verzeichnis `/app` aus dem Container auf den Host.
- [ ] b) Es setzt `/app` als Arbeitsverzeichnis im Image; existiert es nicht, wird es automatisch erstellt. Alle folgenden Anweisungen (`COPY`, `RUN`, `CMD`) laufen relativ zu diesem Pfad.
- [ ] c) Es löscht das Verzeichnis `/app` und legt es neu an.
- [ ] d) Es exportiert das Verzeichnis `/app` als Volume.

---

**C3. Was bewirkt `COPY requirements.txt ./`?**

- [ ] a) Es kopiert die Datei `requirements.txt` aus dem Container auf den Host.
- [ ] b) Es kopiert die Datei `requirements.txt` aus dem Build-Kontext ins Arbeitsverzeichnis (`/app`) des Images.
- [ ] c) Es kopiert das gesamte aktuelle Verzeichnis ins Image.
- [ ] d) Es lädt die beiden Dateien von Docker Hub herunter.

---

**C4. Was bewirkt `RUN pip install -r requirements.txt`?**

- [ ] a) Der Befehl wird **beim Container-Start** ausgeführt und installiert jedes Mal die Abhängigkeiten neu.
- [ ] b) Der Befehl wird **beim Image-Build** ausgeführt und installiert die in `requirements.txt` aufgelisteten Python-Pakete ins Image.
- [ ] c) Der Befehl lädt die Datei `requirements.txt` aus dem Internet herunter.
- [ ] d) Der Befehl ist optional und kann auch weggelassen werden, wenn `python:3.11-slim` als Basis verwendet wird.

---

**C5. Was bewirkt `CMD ["python", "app.py"]`?**

- [ ] a) Es führt `python app.py` einmal beim Image-Build aus.
- [ ] b) Es definiert den Hauptprozess (PID 1) des Containers: beim Start des Containers wird `python app.py` ausgeführt. Beendet sich dieser Prozess, stoppt der Container.
- [ ] c) Es installiert das Paket `python` ins Image.
- [ ] d) Es öffnet eine interaktive Python-Shell, sobald jemand sich per `docker exec` verbindet.

---

### ⭐ Bonusfrage

**C6. Stellt euch vor, ihr wollt im Dockerfile zusätzlich noch ein System-Paket installieren – etwa so:**

```dockerfile
RUN apt-get update
RUN apt-get install -y curl
RUN rm -rf /var/lib/apt/lists/*
```

**Eine erfahrene Kollegin schreibt das stattdessen so:**

```dockerfile
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
```

**Warum ist die zweite Variante besser?**

- [ ] a) Weil `&&` die Befehle parallel ausführt und das den Build beschleunigt.
- [ ] b) Weil Docker bei mehreren `RUN`-Anweisungen einen Syntaxfehler wirft.
- [ ] c) Weil alle drei Schritte zu **einem** Layer zusammengefasst werden. So bleibt das Image schlank – die heruntergeladenen Paketlisten existieren nicht in einem eigenen Zwischen-Layer, der sie weiter mitschleift.
- [ ] d) Weil `&&` automatisch fehlerhafte Befehle überspringt und der Build dadurch robuster wird.
