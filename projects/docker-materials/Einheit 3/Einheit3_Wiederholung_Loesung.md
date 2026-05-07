# Lösung – Wiederholung Einheit 3: Dockerfiles & eigene Images

---

## Teil A – Multiple Choice

| # | Antwort | Begründung |
|---|---|---|
| **1** | **b)** | Ein Dockerfile ist eine einfache Textdatei mit Anweisungen – wie ein Kochrezept. Wird zeilenweise von oben nach unten ausgeführt. |
| **2** | **c)** | Anweisungen werden strikt von oben nach unten abgearbeitet. Reihenfolge ist relevant fürs Caching (häufig wechselnde Dinge gehören nach unten). |
| **3** | **c)** | (Fast) jede Anweisung erzeugt einen eigenen Layer. Genau deshalb fasst man verwandte Befehle in einer `RUN`-Anweisung mit `&&` zusammen, um nicht unnötig viele Layer zu erzeugen. |
| **4** | **b)** | `FROM` ist (in der Regel) die erste Anweisung im Dockerfile – sie legt das Basis-Image fest. |
| **5** | **b)** | `RUN` läuft **beim Build** des Images, nicht beim Container-Start. Beispiel: Pakete installieren, Code kompilieren. |
| **6** | **b)** | `WORKDIR` setzt das Arbeitsverzeichnis im Image; nicht-existente Pfade werden automatisch erstellt. Gilt für alle folgenden Anweisungen. |
| **7** | **c)** | `CMD` definiert den Hauptprozess (PID 1), der beim Container-**Start** ausgeführt wird. Pro Dockerfile nur ein wirksames `CMD`. Beendet sich der Prozess → Container stoppt sofort. |
| **8** | **a)** | Der `.` ist der Build-Kontext: das Verzeichnis, das Docker beim Build sieht und aus dem `COPY` Dateien zieht. `..` und absolute Pfade funktionieren bewusst nicht. |
| **9** | **c)** | `&&` fasst Befehle zu einem Layer zusammen → schlankeres Image, keine „Zwischenstände" als Layer (z. B. apt-Paketlisten, die danach gelöscht werden, würden sonst trotzdem im vorherigen Layer erhalten bleiben). |
| **10** | **b)** | Layer-Caching: unveränderte Anweisungen werden aus dem Cache genommen. Erst ab der ersten geänderten Zeile wird neu gebaut – deshalb gehört volatiler Code (App-Code) im Dockerfile **unter** stabile Schritte (Dependency-Installation). |

---

## Teil B – Lückentext

| # | Lösung | Anmerkung |
|---|---|---|
| 1 | **Textdatei** | einfaches Plain-Text-Format |
| 2 | **Kochrezept** (Bauplan / Rezept) | Schritt-für-Schritt-Anweisungen |
| 3 | **oben nach unten** | strikt sequentiell |
| 4 | **Layer** (Schicht) | jede Anweisung = ein Layer |
| 5 | **`FROM`** | erste Anweisung |
| 6 | **Basis-Image** (Base Image) | Fundament des neuen Images |
| 7 | **`WORKDIR`** | Arbeitsverzeichnis |
| 8 | **`COPY`** | Dateien aus dem Build-Kontext ins Image |
| 9 | **`RUN`** | beim Build ausgeführt |
| 10 | **`CMD`** | beim Container-Start ausgeführt |
| 11 | **Build-Kontext** | das Verzeichnis, das Docker während des Builds sieht |
| 12 | **`-t`** (Tag) | Name + Tag des Images |
| 13 | **`&&`** | UND-Verkettung in der Shell |
| 14 | **Cache** (Caching-Mechanismus) | Layer-Caching beschleunigt Re-Builds |

---

## Teil C – Dockerfile-Analyse

### Freitext-Lösung (Musterantworten)

**Zeile 1 – `FROM python:3.11-slim`**

> Legt das Basis-Image fest. `python:3.11-slim` ist ein schlankes Image (basiert auf Debian-Slim) mit bereits vorinstalliertem Python 3.11. Damit muss man Python nicht selbst installieren und das Image bleibt klein.

**Zeile 2 – `WORKDIR /app`**

> Setzt `/app` als Arbeitsverzeichnis im Image. Existiert das Verzeichnis nicht, wird es automatisch erstellt. Alle folgenden Anweisungen (`COPY`, `RUN`, `CMD`) operieren relativ zu diesem Pfad.

**Zeile 3 – `COPY requirements.txt ./`**

> Kopiert nur die Datei `requirements.txt` aus dem Build-Kontext (Projektverzeichnis auf dem Host) ins Arbeitsverzeichnis `/app` im Image. `./` bezieht sich dabei auf das aktuell gesetzte `WORKDIR`. **Wichtig:** Hier wird bewusst noch **nicht** der App-Code kopiert – das passiert erst weiter unten.

**Zeile 4 – `RUN pip install -r requirements.txt`**

> Wird **beim Build** ausgeführt. Liest die Datei `requirements.txt` und installiert alle dort aufgelisteten Python-Pakete (z. B. Flask, requests, …) ins Image. So sind die Abhängigkeiten bereits Teil des Images und müssen beim Container-Start nicht mehr nachgezogen werden.

**Zeile 5 – `COPY app.py ./`**

> Kopiert nun den eigentlichen App-Code (`app.py`) aus dem Build-Kontext ins Arbeitsverzeichnis. Die Trennung von `requirements.txt` (Zeile 3) und `app.py` (Zeile 5) ist eine bewusste Optimierung für das **Layer-Caching**: Solange sich `requirements.txt` nicht ändert, kann Docker die teure `pip install`-Schicht aus dem Cache wiederverwenden. Bei jeder Code-Änderung an `app.py` wird nur dieser letzte (billige) Schritt neu gebaut – nicht das komplette Dependency-Setup.

**Zeile 6 – `CMD ["python", "app.py"]`**

> Definiert den Hauptprozess (PID 1), der beim Container-**Start** ausgeführt wird. `python app.py` startet die App. Beendet sich dieser Prozess, stoppt der Container automatisch. Die JSON-Array-Schreibweise (Exec-Form) sorgt dafür, dass kein Shell-Wrapper dazwischenliegt – Signale wie `SIGTERM` kommen direkt bei der App an, was sauberen Shutdown ermöglicht.

---

### Multiple Choice – Lösung

| # | Antwort | Kurzbegründung |
|---|---|---|
| **C1** | **b)** | `FROM` legt das Basis-Image fest – hier ein schlankes Python-3.11-Image. |
| **C2** | **b)** | `WORKDIR` setzt `/app` als Arbeitsverzeichnis und erstellt es bei Bedarf. Alle nachfolgenden Anweisungen sind relativ dazu. |
| **C3** | **b)** | Kopiert die Datei `requirements.txt` aus dem **Build-Kontext** ins Arbeitsverzeichnis (`/app`) des Images. Bewusst nur diese Datei (nicht der App-Code) – wegen Layer-Caching. |
| **C4** | **b)** | `RUN` läuft beim Build (nicht beim Container-Start). Die Pakete aus `requirements.txt` werden ins Image installiert. |
| **C5** | **b)** | `CMD` definiert den Hauptprozess (PID 1) beim Container-Start. Endet er, stoppt der Container. |
| **C6** *(Bonus)* | **c)** | `&&` fasst alle drei Schritte zu **einem** Layer zusammen. Wichtig: Bei drei separaten `RUN`-Anweisungen würden die heruntergeladenen Paketlisten im zweiten Layer landen – das `rm -rf` im dritten Layer markiert sie zwar als gelöscht, aber sie sind weiterhin im darunterliegenden Layer enthalten und blähen das Image auf. Antworten a, b und d sind technisch falsch: `&&` führt **sequenziell** aus, mehrere `RUN` sind syntaktisch erlaubt, und `&&` bricht ab, wenn ein Befehl fehlschlägt (kein Überspringen). |
