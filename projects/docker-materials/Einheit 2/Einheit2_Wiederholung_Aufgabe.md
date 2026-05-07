# Wiederholung – Einheit 2: Docker Images & Container

**Bearbeitungszeit:** ca. 20–25 Minuten
**Hilfsmittel:** keine (Foliensatz nur, wenn ihr nicht weiterkommt)

---

## Teil A – Multiple Choice

> Pro Frage ist **eine** Antwort korrekt, sofern nicht anders vermerkt.

---

**1. Welche Aussage zur Beziehung zwischen Image und Container ist richtig?**

- [ ] a) Ein Image ist eine laufende Instanz eines Containers.
- [ ] b) Image und Container sind dasselbe – nur unterschiedliche Namen.
- [ ] c) Das Image ist die Vorlage (vergleichbar mit einer Klasse), der Container die Instanz davon (vergleichbar mit einem Objekt).
- [ ] d) Ein Container ist die Vorlage, aus der ein Image erstellt wird.

---

**2. Wie ist ein Docker-Image aufgebaut?**

- [ ] a) Als eine einzelne, große Datei mit dem gesamten Dateisystem.
- [ ] b) Aus mehreren übereinanderliegenden, schreibgeschützten Layern (Schichten).
- [ ] c) Aus genau zwei Schichten: Betriebssystem und Anwendung.
- [ ] d) Aus mehreren beschreibbaren Layern, die jederzeit verändert werden können.

---

**3. Was ist der Hauptvorteil von Layer-Sharing zwischen Images?**

- [ ] a) Container starten dadurch schneller.
- [ ] b) Identische Layer werden nur einmal auf der Festplatte gespeichert – das spart Speicherplatz.
- [ ] c) Layer-Sharing erhöht die Sicherheit, weil Layer signiert werden.
- [ ] d) Es ermöglicht das gleichzeitige Ausführen mehrerer Container auf einem Layer.

---

**4. Wofür steht der Tag `:latest`?**

- [ ] a) Für die garantiert neueste, stabile Version eines Images.
- [ ] b) Für den Standard-Tag, der verwendet wird, wenn man keinen Tag angibt – er ist aber **nicht** automatisch die neueste Version.
- [ ] c) Für den Long-Term-Support des Herstellers.
- [ ] d) Für das kleinste verfügbare Image-Format.

---

**5. Warum sollte man in Produktion `:latest` vermeiden?**

- [ ] a) Weil `:latest`-Images grundsätzlich unsicher sind.
- [ ] b) Weil der Inhalt sich über die Zeit ändern kann und so plötzlich ein anderes Image gezogen wird – das macht Builds nicht reproduzierbar.
- [ ] c) Weil `:latest`-Images mehr Speicherplatz brauchen.
- [ ] d) Weil `:latest` nur lokal funktioniert und nicht von Docker Hub gezogen werden kann.

---

**6. Welche Aussage zu den Image-Varianten ist korrekt?**

- [ ] a) `slim` ist immer kleiner als `alpine`.
- [ ] b) `alpine`-Varianten basieren auf einem minimalen Linux und können Kompatibilitätsprobleme verursachen (z. B. mit manchen Python-Paketen).
- [ ] c) Die Standard-Variante enthält weniger Tools als die `slim`-Variante.
- [ ] d) Alle Varianten sind gleich groß, sie unterscheiden sich nur im Namen.

---

**7. Was bedeutet es, einen Container im Detached-Modus (`-d`) zu starten?**

- [ ] a) Der Container wird automatisch nach dem Beenden gelöscht.
- [ ] b) Der Container läuft im Hintergrund und gibt das Terminal sofort wieder frei.
- [ ] c) Der Container ist vom Host-Netzwerk getrennt.
- [ ] d) Der Container läuft im interaktiven Modus mit einem Terminal.

---

**8. Welches Format hat das Port-Mapping mit `-p`?**

- [ ] a) `-p <Container-Port>:<Host-Port>`
- [ ] b) `-p <Host-Port>:<Container-Port>`
- [ ] c) `-p <Host-Port>-<Container-Port>`
- [ ] d) `-p <Container-IP>:<Host-IP>`

---

**9. Was bewirkt das Flag `--rm` beim Befehl `docker run`?**

- [ ] a) Der Container wird sofort gestoppt.
- [ ] b) Das zugrundeliegende Image wird nach dem Lauf gelöscht.
- [ ] c) Der Container wird nach dem Beenden automatisch gelöscht – ideal für einmalige Befehle und Tests.
- [ ] d) Es entfernt alle alten Container vor dem Start.

---

**10. Worin unterscheiden sich `docker stop` und `docker kill`?**

- [ ] a) `stop` sendet zuerst ein SIGTERM (graceful shutdown) und nach Timeout ein SIGKILL; `kill` sendet sofort SIGKILL.
- [ ] b) `kill` ist die freundlichere Variante, `stop` beendet sofort.
- [ ] c) Beide Befehle sind funktional identisch, nur die Schreibweise unterscheidet sich.
- [ ] d) `stop` löscht den Container, `kill` lässt ihn nur pausieren.

---

## Teil B – Lückentext

> Fülle die Lücken sinnvoll aus. Pro Lücke ist **ein** Begriff (oder eine kurze Phrase) gemeint.

Ein ********\_\_******** (1) ist die Vorlage für einen Container und enthält alle benötigten Daten – Code, Abhängigkeiten und Konfiguration. Aus diesem Bauplan werden anschließend ein oder mehrere ********\_\_******** (2) instanziiert.

Ein Image ist nicht eine einzelne Datei, sondern besteht aus mehreren übereinanderliegenden ********\_\_******** (3). Diese sind alle ********\_\_******** (4), das heißt sie können nach dem Bau nicht mehr verändert werden. Wenn zwei Images denselben Layer verwenden, wird dieser nur einmal gespeichert – das nennt man ********\_\_******** (5).

Images werden über das Format `<name>:<tag>` adressiert. Wird beim Pull oder Run kein Tag angegeben, verwendet Docker automatisch den Tag ********\_\_******** (6). In der Produktion sollte man stattdessen lieber eine ********\_\_******** (7) Version angeben, damit Builds reproduzierbar bleiben.

Für Produktionsumgebungen wird häufig die ********\_\_******** (8)-Variante eines Images empfohlen, weil sie schlanker ist als das Standard-Image, aber im Vergleich zur ********\_\_******** (9)-Variante (basierend auf einem minimalen Linux) weniger Kompatibilitätsprobleme verursacht.

Wenn man einen Container im Hintergrund laufen lassen möchte, verwendet man das Flag ********\_\_******** (10). Möchte man dagegen interaktiv mit einer Shell im Container arbeiten, kombiniert man die Flags ********\_\_******** (11). Damit ein Container von außen über das Netzwerk erreichbar ist, muss man mit der Option ********\_\_******** (12) einen Host-Port auf einen Container-Port abbilden.

Images von Drittanbietern bezieht man hauptsächlich über die zentrale Image-Registry ********\_\_******** (13). Dort gibt es offizielle Images, verifizierte Organisationen und Community-Images – wobei bei letzteren besonders auf ********\_\_******** (14) geachtet werden sollte.

---

## Teil C – Befehle

> Schreibt für jede Aufgabe den vollständigen Docker-Befehl auf. Es geht um die korrekte Syntax inkl. Flags.

**C1.** Startet einen `nginx`-Container im Hintergrund mit dem Namen `mein-web`. Der Container soll auf eurem Rechner über Port `8080` erreichbar sein (Container lauscht intern auf Port `80`).

```
# Befehl:

```

**C2.** Öffnet eine interaktive Bash-Shell in einem laufenden Container mit dem Namen `mein-web`.

```
# Befehl:

```

**C3.** Lasst euch die Logs des Containers `mein-web` live anzeigen (so dass neue Log-Einträge automatisch erscheinen).

```
# Befehl:

```

**C4.** Löscht alle gestoppten Container auf einmal.

```
# Befehl:

```
