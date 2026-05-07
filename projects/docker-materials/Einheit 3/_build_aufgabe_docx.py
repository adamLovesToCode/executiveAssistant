"""Erzeugt Einheit3_Wiederholung_Aufgabe.docx aus dem Markdown-Aufgabenblatt."""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

OUT = "Einheit3_Wiederholung_Aufgabe.docx"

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


def add_question(number, question_text, options, prefix="", before=10):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(4)
    label = f"{prefix}{number}. {question_text}" if prefix else f"{number}. {question_text}"
    r = p.add_run(label)
    r.bold = True
    for letter, text in options:
        op = doc.add_paragraph()
        op.paragraph_format.left_indent = Cm(0.6)
        op.paragraph_format.space_after = Pt(2)
        op.add_run("☐  ")
        op.add_run(f"{letter}) {text}")


def hrule():
    p = doc.add_paragraph()
    p_pr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "999999")
    pBdr.append(bottom)
    p_pr.append(pBdr)


def shade_paragraph(paragraph, fill_hex):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill_hex)
    pPr.append(shd)


def add_dockerfile(lines):
    """Rendert ein Dockerfile als Codeblock mit Hintergrundschattierung."""
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = Cm(0.4)
        run = p.add_run(line if line else " ")
        run.font.name = "Consolas"
        run.font.size = Pt(11)
        shade_paragraph(p, "F2F2F2")


def add_writing_lines(n=2):
    for _ in range(n):
        line = doc.add_paragraph()
        line.paragraph_format.space_after = Pt(0)
        line.paragraph_format.space_before = Pt(2)
        run = line.add_run("_" * 95)
        run.font.name = "Consolas"
        run.font.size = Pt(10)


def add_hint_box(lines):
    """Hinweis-Box mit Hintergrundschattierung."""
    for i, line in enumerate(lines):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2 if i > 0 else 8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.left_indent = Cm(0.3)
        p.paragraph_format.right_indent = Cm(0.3)
        runs = line if isinstance(line, list) else [("normal", line)]
        for kind, text in runs:
            r = p.add_run(text)
            r.font.size = Pt(10.5)
            if kind == "bold":
                r.bold = True
            elif kind == "italic":
                r.italic = True
        shade_paragraph(p, "FFF8DC")


def add_page_break():
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)


# ---------- Titel ----------
title = doc.add_heading("Wiederholung – Einheit 3: Dockerfiles & eigene Images", level=0)
for run in title.runs:
    run.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)

# Name / Datum
info = doc.add_paragraph()
info.add_run("Name: ").bold = True
info.add_run("_" * 40 + "      ")
info.add_run("Datum: ").bold = True
info.add_run("_" * 20)

add_meta_para("Bearbeitungszeit:", "ca. 25–30 Minuten")
add_meta_para("Hilfsmittel:", "keine (Foliensatz nur, wenn ihr nicht weiterkommt)")

hrule()

# ---------- Teil A ----------
add_heading("Teil A – Multiple Choice", level=1)
add_para("Pro Frage ist eine Antwort korrekt, sofern nicht anders vermerkt.", italic=True)

questions_a = [
    (
        "Was ist ein Dockerfile?",
        [
            ("a", "Eine Binärdatei, die Docker direkt ausführt."),
            ("b", "Eine einfache Textdatei mit Anweisungen, wie ein Image gebaut werden soll – vergleichbar mit einem Kochrezept."),
            ("c", "Ein Konfigurationsformat speziell für Docker Hub, das nur online funktioniert."),
            ("d", "Ein laufender Container, der Befehle entgegennimmt."),
        ],
    ),
    (
        "In welcher Reihenfolge werden die Anweisungen in einem Dockerfile ausgeführt?",
        [
            ("a", "Zufällig – Docker entscheidet zur Laufzeit."),
            ("b", "Von unten nach oben."),
            ("c", "Von oben nach unten, Zeile für Zeile."),
            ("d", "Parallel, alle gleichzeitig."),
        ],
    ),
    (
        "Welche Aussage über Anweisungen und Layer ist korrekt?",
        [
            ("a", "Das gesamte Dockerfile erzeugt genau einen Layer."),
            ("b", "Nur RUN-Anweisungen erzeugen Layer."),
            ("c", "(Fast) jede Anweisung erzeugt einen eigenen Layer im resultierenden Image."),
            ("d", "Layer werden erst beim Container-Start erzeugt."),
        ],
    ),
    (
        "Welche Anweisung muss in einem Dockerfile (in der Regel) als Erstes stehen?",
        [
            ("a", "RUN"),
            ("b", "FROM"),
            ("c", "CMD"),
            ("d", "WORKDIR"),
        ],
    ),
    (
        "Wann werden RUN-Befehle ausgeführt?",
        [
            ("a", "Jedes Mal, wenn der Container gestartet wird."),
            ("b", "Beim Build des Images – also einmalig, während das Image gebaut wird."),
            ("c", "Nur, wenn man docker exec aufruft."),
            ("d", "Beide, sowohl beim Build als auch beim Container-Start."),
        ],
    ),
    (
        "Wofür wird WORKDIR verwendet?",
        [
            ("a", "Es lädt das Arbeitsverzeichnis vom Host in den Container."),
            ("b", "Es setzt das Arbeitsverzeichnis im Image. Alle nachfolgenden Anweisungen (RUN, COPY, CMD) beziehen sich darauf. Existiert das Verzeichnis nicht, wird es automatisch erstellt."),
            ("c", "Es definiert, in welches Verzeichnis das fertige Image exportiert wird."),
            ("d", "Es legt fest, in welchem Verzeichnis Docker nach dem Dockerfile sucht."),
        ],
    ),
    (
        "Welche Aussage zu CMD ist korrekt?",
        [
            ("a", "CMD definiert den Befehl, der beim Image-Build ausgeführt wird."),
            ("b", "Ein Dockerfile kann beliebig viele CMD-Anweisungen enthalten – alle werden nacheinander ausgeführt."),
            ("c", "CMD definiert den Hauptprozess (PID 1), der beim Container-Start ausgeführt wird. Wird dieser beendet, stoppt der Container."),
            ("d", "CMD und RUN sind funktional identisch."),
        ],
    ),
    (
        "Was ist der Build-Kontext beim Befehl  docker image build -t myapp .  ?",
        [
            ("a", "Der . steht für das aktuelle Verzeichnis – das ist der Build-Kontext, also alle Dateien, die Docker beim Build sehen darf."),
            ("b", "Der . ist ein Platzhalter und kann weggelassen werden."),
            ("c", "Der . referenziert das Root-Verzeichnis des Hosts (/)."),
            ("d", "Der . startet den Build im interaktiven Modus."),
        ],
    ),
    (
        "Warum verbindet man mehrere Shell-Befehle in einer RUN-Anweisung mit && ?",
        [
            ("a", "Weil Docker sonst Syntaxfehler wirft."),
            ("b", "Damit die Befehle parallel ausgeführt werden."),
            ("c", "Damit alle Befehle in einem einzigen Layer zusammengefasst werden – das hält das Image schlank und verhindert „Zwischenstände\" als eigenständige Layer."),
            ("d", "Aus reinen Lesbarkeitsgründen – technisch macht es keinen Unterschied."),
        ],
    ),
    (
        "Was bewirkt das Layer-Caching beim Image-Build?",
        [
            ("a", "Docker baut bei jedem Build alle Layer neu, das Caching ist nur für pull relevant."),
            ("b", "Docker erkennt unveränderte Anweisungen und nutzt das Ergebnis aus einem vorherigen Build wieder. Erst ab der ersten geänderten Zeile wird neu gebaut."),
            ("c", "Caching deaktiviert sich automatisch, sobald die FROM-Anweisung sich ändert – alle anderen Anweisungen werden trotzdem gecached."),
            ("d", "Der Cache wird nur beim Container-Start, nicht beim Build genutzt."),
        ],
    ),
]

for i, (q, opts) in enumerate(questions_a, start=1):
    add_question(i, q, opts)

doc.add_page_break()

# ---------- Teil B ----------
add_heading("Teil B – Lückentext", level=1)
add_para("Fülle die Lücken sinnvoll aus. Pro Lücke ist ein Begriff (oder eine kurze Phrase) gemeint.", italic=True)

paragraphs = [
    [
        "Ein Dockerfile ist im Kern eine einfache ", ("blank", "(1)"),
        " mit Anweisungen, die festlegen, wie ein Image gebaut werden soll – man kann es sich wie ein ",
        ("blank", "(2)"), " vorstellen. Die Anweisungen werden von ", ("blank", "(3)"),
        " ausgeführt, und (fast) jede Anweisung erzeugt einen eigenen ", ("blank", "(4)"),
        " im resultierenden Image.",
    ],
    [
        "Die erste Anweisung in einem Dockerfile ist in der Regel ", ("blank", "(5)"),
        ". Damit wird das ", ("blank", "(6)"),
        " festgelegt – also die Grundlage, auf der das Image aufgebaut wird (z. B. ein schlankes Python-Image).",
    ],
    [
        "Mit der Anweisung ", ("blank", "(7)"),
        " setzt man das Arbeitsverzeichnis im Image; existiert es nicht, wird es automatisch erstellt. Die Anweisung ",
        ("blank", "(8)"), " kopiert Dateien aus dem Build-Kontext ins Image. Mit der Anweisung ",
        ("blank", "(9)"), " führt man Befehle beim Build des Images aus – z. B. um Pakete zu installieren. Die Anweisung ",
        ("blank", "(10)"), " hingegen definiert den Hauptprozess, der beim Start des Containers ausgeführt wird.",
    ],
    [
        "Beim Befehl  docker image build -t myapp .  steht der Punkt am Ende für den ", ("blank", "(11)"),
        " – also das Verzeichnis, das Docker während des Builds sehen darf. Über die Option ", ("blank", "(12)"),
        " wird Name und Tag des Images vergeben.",
    ],
    [
        "Damit das Image möglichst schlank bleibt, fasst man verwandte Shell-Befehle innerhalb einer RUN-Anweisung mit dem Operator ",
        ("blank", "(13)"),
        " zusammen, sodass nur ein einziger Layer entsteht. Außerdem nutzt Docker beim Build einen ",
        ("blank", "(14)"),
        "-Mechanismus: unveränderte Anweisungen müssen nicht neu gebaut werden, was den Build deutlich beschleunigt.",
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

# ---------- Teil C - Seite 1: Dockerfile + Freitext ----------
add_heading("Teil C – Dockerfile-Analyse", level=1)

add_hint_box([
    [("bold", "Hinweis (vor Beginn lesen!)")],
    [
        ("italic", "Für die, die eine Herausforderung suchen: "),
        ("normal", "Bevor du zum Multiple-Choice-Teil auf der nächsten Seite übergehst, versuche in "),
        ("bold", "eigenen Worten"),
        ("normal", " zu erläutern, was jede einzelne Zeile des Dockerfiles macht."),
    ],
    [
        ("italic", "Die, die das alles vergessen haben: "),
        ("normal", "könnt ihr euch direkt am Multiple-Choice-Teil orientieren – die Antworten dort dienen als Hilfestellung."),
    ],
])

add_heading("Das Dockerfile", level=2)

dockerfile_lines = [
    "FROM python:3.11-slim",
    "WORKDIR /app",
    "COPY requirements.txt ./",
    "RUN pip install -r requirements.txt",
    "COPY app.py ./",
    'CMD ["python", "app.py"]',
]
add_dockerfile(dockerfile_lines)

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(8)
r = p.add_run("Kontext: ")
r.bold = True
p.add_run("Eine einfache Python-App. Im Projektordner liegen ")
r2 = p.add_run("app.py")
r2.font.name = "Consolas"
p.add_run(", ")
r3 = p.add_run("requirements.txt")
r3.font.name = "Consolas"
p.add_run(" und das Dockerfile.")

add_heading("Freitext (optional – für die Mutigen)", level=2)
add_para("Erkläre in eigenen Worten, was jede Zeile macht:", italic=True)


def freitext_entry(label_zeile, label_code):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    r1 = p.add_run(f"{label_zeile} – ")
    r1.bold = True
    r2 = p.add_run(label_code)
    r2.bold = True
    r2.font.name = "Consolas"
    add_writing_lines(2)


freitext_entry("Zeile 1", "FROM python:3.11-slim")
freitext_entry("Zeile 2", "WORKDIR /app")
freitext_entry("Zeile 3", "COPY requirements.txt ./")
freitext_entry("Zeile 4", "RUN pip install -r requirements.txt")
freitext_entry("Zeile 5", "COPY app.py ./")
freitext_entry("Zeile 6", 'CMD ["python", "app.py"]')

add_page_break()

# ---------- Teil C - Seite 2: MC ----------
add_heading("Teil C (Fortsetzung) – Multiple Choice zum Dockerfile", level=1)
add_para("Eine korrekte Antwort pro Frage. Diese Fragen beziehen sich auf das Dockerfile von der vorherigen Seite.", italic=True)

# Dockerfile zur Erinnerung kompakt nochmal anzeigen
add_para("Zur Erinnerung – das Dockerfile:", italic=True, space_after=2)
add_dockerfile(dockerfile_lines)

questions_c = [
    (
        "Was bewirkt  FROM python:3.11-slim ?",
        [
            ("a", "Es lädt die Datei python:3.11-slim aus dem Build-Kontext."),
            ("b", "Es legt das Basis-Image fest, auf dem das neue Image aufgebaut wird – hier ein schlankes Image mit vorinstalliertem Python 3.11."),
            ("c", "Es installiert Python 3.11 von Grund auf."),
            ("d", "Es definiert den Standardbefehl, der beim Container-Start ausgeführt wird."),
        ],
    ),
    (
        "Was bewirkt  WORKDIR /app ?",
        [
            ("a", "Es kopiert das Verzeichnis /app aus dem Container auf den Host."),
            ("b", "Es setzt /app als Arbeitsverzeichnis im Image; existiert es nicht, wird es automatisch erstellt. Alle folgenden Anweisungen (COPY, RUN, CMD) laufen relativ zu diesem Pfad."),
            ("c", "Es löscht das Verzeichnis /app und legt es neu an."),
            ("d", "Es exportiert das Verzeichnis /app als Volume."),
        ],
    ),
    (
        "Was bewirkt  COPY requirements.txt ./ ?",
        [
            ("a", "Es kopiert die Datei requirements.txt aus dem Container auf den Host."),
            ("b", "Es kopiert die Datei requirements.txt aus dem Build-Kontext ins Arbeitsverzeichnis (/app) des Images."),
            ("c", "Es kopiert das gesamte aktuelle Verzeichnis ins Image."),
            ("d", "Es lädt die beiden Dateien von Docker Hub herunter."),
        ],
    ),
    (
        "Was bewirkt  RUN pip install -r requirements.txt ?",
        [
            ("a", "Der Befehl wird beim Container-Start ausgeführt und installiert jedes Mal die Abhängigkeiten neu."),
            ("b", "Der Befehl wird beim Image-Build ausgeführt und installiert die in requirements.txt aufgelisteten Python-Pakete ins Image."),
            ("c", "Der Befehl lädt die Datei requirements.txt aus dem Internet herunter."),
            ("d", "Der Befehl ist optional und kann auch weggelassen werden, wenn python:3.11-slim als Basis verwendet wird."),
        ],
    ),
    (
        'Was bewirkt  CMD ["python", "app.py"] ?',
        [
            ("a", "Es führt python app.py einmal beim Image-Build aus."),
            ("b", "Es definiert den Hauptprozess (PID 1) des Containers: beim Start des Containers wird python app.py ausgeführt. Beendet sich dieser Prozess, stoppt der Container."),
            ("c", "Es installiert das Paket python ins Image."),
            ("d", "Es öffnet eine interaktive Python-Shell, sobald jemand sich per docker exec verbindet."),
        ],
    ),
]

for i, (q, opts) in enumerate(questions_c, start=1):
    add_question(i, q, opts, prefix="C")

# ---------- Bonusfrage ----------
hrule()
p_bonus = doc.add_paragraph()
p_bonus.paragraph_format.space_before = Pt(12)
r_bonus = p_bonus.add_run("⭐ Bonusfrage")
r_bonus.bold = True
r_bonus.font.size = Pt(13)
r_bonus.font.color.rgb = RGBColor(0xC0, 0x80, 0x00)

p_intro = doc.add_paragraph()
p_intro.paragraph_format.space_before = Pt(6)
r = p_intro.add_run(
    "C6. Stellt euch vor, ihr wollt im Dockerfile zusätzlich noch ein System-Paket installieren – etwa so:"
)
r.bold = True

add_dockerfile([
    "RUN apt-get update",
    "RUN apt-get install -y curl",
    "RUN rm -rf /var/lib/apt/lists/*",
])

add_para("Eine erfahrene Kollegin schreibt das stattdessen so:", bold=True, space_after=2)

add_dockerfile([
    "RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*",
])

add_para("Warum ist die zweite Variante besser?", bold=True, space_after=4)

bonus_options = [
    ("a", "Weil && die Befehle parallel ausführt und das den Build beschleunigt."),
    ("b", "Weil Docker bei mehreren RUN-Anweisungen einen Syntaxfehler wirft."),
    ("c", "Weil alle drei Schritte zu einem Layer zusammengefasst werden. So bleibt das Image schlank – die heruntergeladenen Paketlisten existieren nicht in einem eigenen Zwischen-Layer, der sie weiter mitschleift."),
    ("d", "Weil && automatisch fehlerhafte Befehle überspringt und der Build dadurch robuster wird."),
]
for letter, text in bonus_options:
    op = doc.add_paragraph()
    op.paragraph_format.left_indent = Cm(0.6)
    op.paragraph_format.space_after = Pt(2)
    op.add_run("☐  ")
    op.add_run(f"{letter}) {text}")

doc.save(OUT)
print(f"Geschrieben: {OUT}")
