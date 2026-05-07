"""Erzeugt Einheit2_Wiederholung_Aufgabe.docx aus dem Markdown-Aufgabenblatt."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = "Einheit2_Wiederholung_Aufgabe.docx"

doc = Document()

# Seitenränder
for section in doc.sections:
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)

# Standard-Schrift
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)


def add_heading(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
    return h


def add_para(text, bold=False, italic=False, size=None, space_after=6):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    if size:
        run.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(space_after)
    return p


def add_meta_para(label, value):
    p = doc.add_paragraph()
    r1 = p.add_run(label)
    r1.bold = True
    p.add_run(" " + value)
    return p


def add_question(number, question_text, options):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f"{number}. {question_text}")
    r.bold = True
    for letter, text in options:
        op = doc.add_paragraph()
        op.paragraph_format.left_indent = Cm(0.6)
        op.paragraph_format.space_after = Pt(2)
        op.add_run("☐  ")
        op.add_run(f"{letter}) {text}")


def add_command_task(label, description, lines=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(f"{label} ")
    r.bold = True
    p.add_run(description)
    # Schreiblinien
    for _ in range(lines):
        line = doc.add_paragraph()
        line.paragraph_format.space_after = Pt(0)
        line.paragraph_format.space_before = Pt(0)
        run = line.add_run("_" * 95)
        run.font.name = "Consolas"
        run.font.size = Pt(10)


def hrule():
    p = doc.add_paragraph()
    p_pr = p._p.get_or_add_pPr()
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "999999")
    pBdr.append(bottom)
    p_pr.append(pBdr)


# ---------- Titel ----------
title = doc.add_heading("Wiederholung – Einheit 2: Docker Images & Container", level=0)
for run in title.runs:
    run.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)

# Name / Datum Zeile
info = doc.add_paragraph()
info.add_run("Name: ").bold = True
info.add_run("_" * 40 + "      ")
info.add_run("Datum: ").bold = True
info.add_run("_" * 20)

add_meta_para("Bearbeitungszeit:", "ca. 20–25 Minuten")
add_meta_para("Hilfsmittel:", "keine (Foliensatz nur, wenn ihr nicht weiterkommt)")

hrule()

# ---------- Teil A ----------
add_heading("Teil A – Multiple Choice", level=1)
add_para("Pro Frage ist eine Antwort korrekt, sofern nicht anders vermerkt.", italic=True)

questions = [
    (
        "Welche Aussage zur Beziehung zwischen Image und Container ist richtig?",
        [
            ("a", "Ein Image ist eine laufende Instanz eines Containers."),
            ("b", "Image und Container sind dasselbe – nur unterschiedliche Namen."),
            ("c", "Das Image ist die Vorlage (vergleichbar mit einer Klasse), der Container die Instanz davon (vergleichbar mit einem Objekt)."),
            ("d", "Ein Container ist die Vorlage, aus der ein Image erstellt wird."),
        ],
    ),
    (
        "Wie ist ein Docker-Image aufgebaut?",
        [
            ("a", "Als eine einzelne, große Datei mit dem gesamten Dateisystem."),
            ("b", "Aus mehreren übereinanderliegenden, schreibgeschützten Layern (Schichten)."),
            ("c", "Aus genau zwei Schichten: Betriebssystem und Anwendung."),
            ("d", "Aus mehreren beschreibbaren Layern, die jederzeit verändert werden können."),
        ],
    ),
    (
        "Was ist der Hauptvorteil von Layer-Sharing zwischen Images?",
        [
            ("a", "Container starten dadurch schneller."),
            ("b", "Identische Layer werden nur einmal auf der Festplatte gespeichert – das spart Speicherplatz."),
            ("c", "Layer-Sharing erhöht die Sicherheit, weil Layer signiert werden."),
            ("d", "Es ermöglicht das gleichzeitige Ausführen mehrerer Container auf einem Layer."),
        ],
    ),
    (
        "Wofür steht der Tag :latest?",
        [
            ("a", "Für die garantiert neueste, stabile Version eines Images."),
            ("b", "Für den Standard-Tag, der verwendet wird, wenn man keinen Tag angibt – er ist aber nicht automatisch die neueste Version."),
            ("c", "Für den Long-Term-Support des Herstellers."),
            ("d", "Für das kleinste verfügbare Image-Format."),
        ],
    ),
    (
        "Warum sollte man in Produktion :latest vermeiden?",
        [
            ("a", "Weil :latest-Images grundsätzlich unsicher sind."),
            ("b", "Weil der Inhalt sich über die Zeit ändern kann und so plötzlich ein anderes Image gezogen wird – das macht Builds nicht reproduzierbar."),
            ("c", "Weil :latest-Images mehr Speicherplatz brauchen."),
            ("d", "Weil :latest nur lokal funktioniert und nicht von Docker Hub gezogen werden kann."),
        ],
    ),
    (
        "Welche Aussage zu den Image-Varianten ist korrekt?",
        [
            ("a", "slim ist immer kleiner als alpine."),
            ("b", "alpine-Varianten basieren auf einem minimalen Linux und können Kompatibilitätsprobleme verursachen (z. B. mit manchen Python-Paketen)."),
            ("c", "Die Standard-Variante enthält weniger Tools als die slim-Variante."),
            ("d", "Alle Varianten sind gleich groß, sie unterscheiden sich nur im Namen."),
        ],
    ),
    (
        "Was bedeutet es, einen Container im Detached-Modus (-d) zu starten?",
        [
            ("a", "Der Container wird automatisch nach dem Beenden gelöscht."),
            ("b", "Der Container läuft im Hintergrund und gibt das Terminal sofort wieder frei."),
            ("c", "Der Container ist vom Host-Netzwerk getrennt."),
            ("d", "Der Container läuft im interaktiven Modus mit einem Terminal."),
        ],
    ),
    (
        "Welches Format hat das Port-Mapping mit -p?",
        [
            ("a", "-p <Container-Port>:<Host-Port>"),
            ("b", "-p <Host-Port>:<Container-Port>"),
            ("c", "-p <Host-Port>-<Container-Port>"),
            ("d", "-p <Container-IP>:<Host-IP>"),
        ],
    ),
    (
        "Was bewirkt das Flag --rm beim Befehl docker run?",
        [
            ("a", "Der Container wird sofort gestoppt."),
            ("b", "Das zugrundeliegende Image wird nach dem Lauf gelöscht."),
            ("c", "Der Container wird nach dem Beenden automatisch gelöscht – ideal für einmalige Befehle und Tests."),
            ("d", "Es entfernt alle alten Container vor dem Start."),
        ],
    ),
    (
        "Worin unterscheiden sich docker stop und docker kill?",
        [
            ("a", "stop sendet zuerst ein SIGTERM (graceful shutdown) und nach Timeout ein SIGKILL; kill sendet sofort SIGKILL."),
            ("b", "kill ist die freundlichere Variante, stop beendet sofort."),
            ("c", "Beide Befehle sind funktional identisch, nur die Schreibweise unterscheidet sich."),
            ("d", "stop löscht den Container, kill lässt ihn nur pausieren."),
        ],
    ),
]

for i, (q, opts) in enumerate(questions, start=1):
    add_question(i, q, opts)

doc.add_page_break()

# ---------- Teil B ----------
add_heading("Teil B – Lückentext", level=1)
add_para("Fülle die Lücken sinnvoll aus. Pro Lücke ist ein Begriff (oder eine kurze Phrase) gemeint.", italic=True)

BLANK = "_____________ "

paragraphs = [
    [
        "Ein ", ("blank", "(1)"),
        " ist die Vorlage für einen Container und enthält alle benötigten Daten – Code, Abhängigkeiten und Konfiguration. ",
        "Aus diesem Bauplan werden anschließend ein oder mehrere ", ("blank", "(2)"), " instanziiert.",
    ],
    [
        "Ein Image ist nicht eine einzelne Datei, sondern besteht aus mehreren übereinanderliegenden ",
        ("blank", "(3)"), ". Diese sind alle ", ("blank", "(4)"),
        ", das heißt sie können nach dem Bau nicht mehr verändert werden. ",
        "Wenn zwei Images denselben Layer verwenden, wird dieser nur einmal gespeichert – das nennt man ",
        ("blank", "(5)"), ".",
    ],
    [
        "Images werden über das Format <name>:<tag> adressiert. Wird beim Pull oder Run kein Tag angegeben, verwendet Docker automatisch den Tag ",
        ("blank", "(6)"),
        ". In der Produktion sollte man stattdessen lieber eine ", ("blank", "(7)"),
        " Version angeben, damit Builds reproduzierbar bleiben.",
    ],
    [
        "Für Produktionsumgebungen wird häufig die ", ("blank", "(8)"),
        "-Variante eines Images empfohlen, weil sie schlanker ist als das Standard-Image, ",
        "aber im Vergleich zur ", ("blank", "(9)"),
        "-Variante (basierend auf einem minimalen Linux) weniger Kompatibilitätsprobleme verursacht.",
    ],
    [
        "Wenn man einen Container im Hintergrund laufen lassen möchte, verwendet man das Flag ",
        ("blank", "(10)"), ". Möchte man dagegen interaktiv mit einer Shell im Container arbeiten, ",
        "kombiniert man die Flags ", ("blank", "(11)"),
        ". Damit ein Container von außen über das Netzwerk erreichbar ist, muss man mit der Option ",
        ("blank", "(12)"), " einen Host-Port auf einen Container-Port abbilden.",
    ],
    [
        "Images von Drittanbietern bezieht man hauptsächlich über die zentrale Image-Registry ",
        ("blank", "(13)"),
        ". Dort gibt es offizielle Images, verifizierte Organisationen und Community-Images – ",
        "wobei bei letzteren besonders auf ", ("blank", "(14)"), " geachtet werden sollte.",
    ],
]

for parts in paragraphs:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.5
    for part in parts:
        if isinstance(part, tuple) and part[0] == "blank":
            p.add_run("_" * 18 + " ")
            num = p.add_run(part[1])
            num.italic = True
            num.font.size = Pt(9)
            p.add_run(" ")
        else:
            p.add_run(part)

doc.add_page_break()

# ---------- Teil C ----------
add_heading("Teil C – Befehle", level=1)
add_para("Schreibt für jede Aufgabe den vollständigen Docker-Befehl auf. Es geht um die korrekte Syntax inkl. Flags.", italic=True)

add_command_task(
    "C1.",
    "Startet einen nginx-Container im Hintergrund mit dem Namen mein-web. "
    "Der Container soll auf eurem Rechner über Port 8080 erreichbar sein "
    "(Container lauscht intern auf Port 80).",
)
add_command_task(
    "C2.",
    "Öffnet eine interaktive Bash-Shell in einem laufenden Container mit dem Namen mein-web.",
)
add_command_task(
    "C3.",
    "Lasst euch die Logs des Containers mein-web live anzeigen "
    "(so dass neue Log-Einträge automatisch erscheinen).",
)
add_command_task(
    "C4.",
    "Löscht alle gestoppten Container auf einmal.",
)

doc.save(OUT)
print(f"Geschrieben: {OUT}")
