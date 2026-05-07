"""Generates Vergleich_3_Airbnbs.xlsx — one-sheet comparison of 3 Airbnb takeover opportunities."""

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT = "Vergleich_3_Airbnbs.xlsx"

wb = Workbook()
ws = wb.active
ws.title = "Vergleich"

# Styling
BOLD = Font(bold=True)
TITLE = Font(bold=True, size=14)
SECTION_FILL = PatternFill("solid", fgColor="D9E1F2")
RESULT_FILL = PatternFill("solid", fgColor="E2EFDA")
RISK_FILL = PatternFill("solid", fgColor="FFF2CC")
HEADER_FILL = PatternFill("solid", fgColor="305496")
HEADER_FONT = Font(bold=True, color="FFFFFF")
WRAP = Alignment(wrap_text=True, vertical="top")
THIN = Side(border_style="thin", color="BFBFBF")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
EUR = '#,##0 "EUR"'
PCT = '0%'
NUM = '0.0'

# Column widths
ws.column_dimensions["A"].width = 38
ws.column_dimensions["B"].width = 18
ws.column_dimensions["C"].width = 18
ws.column_dimensions["D"].width = 18
ws.column_dimensions["E"].width = 50

row = 1

# Title
ws.cell(row=row, column=1, value="Airbnb-Übernahme — Vergleich 3 Objekte").font = TITLE
ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=5)
row += 1
ws.cell(row=row, column=1, value="Stand: 2026-05-04 · Quelle: SMS Homes Portfolio · Format: brutto, EUR").font = Font(italic=True, color="595959")
ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=5)
row += 2

# Header row
headers = ["Metrik", "Kaufbeuren (Alleeweg 4)", "Blaichach (Grüntenstr. 19)", "Sonthofen (Nordstr. 2b)", "Notiz"]
for col, h in enumerate(headers, 1):
    c = ws.cell(row=row, column=col, value=h)
    c.font = HEADER_FONT
    c.fill = HEADER_FILL
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c.border = BOX
ws.row_dimensions[row].height = 30
HEADER_ROW = row
row += 1


def section(title):
    global row
    c = ws.cell(row=row, column=1, value=title)
    c.font = BOLD
    c.fill = SECTION_FILL
    for col in range(2, 6):
        ws.cell(row=row, column=col).fill = SECTION_FILL
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=5)
    row += 1


def line(label, kf=None, bl=None, so=None, note="", fmt=None, bold=False, fill=None):
    """Write one row. kf/bl/so can be values or formula strings starting with '='."""
    global row
    cells = [label, kf, bl, so, note]
    for col, val in enumerate(cells, 1):
        c = ws.cell(row=row, column=col, value=val)
        c.border = BOX
        if col == 1:
            c.alignment = Alignment(vertical="top", wrap_text=True)
        elif col == 5:
            c.alignment = WRAP
        else:
            c.alignment = Alignment(horizontal="right", vertical="top")
        if bold:
            c.font = BOLD
        if fill:
            c.fill = fill
        if fmt and col in (2, 3, 4) and val is not None:
            c.number_format = fmt
    row += 1


# === Block 1: Stammdaten ===
section("Stammdaten")
line("Adresse", "Alleeweg 4, 87600 Kaufbeuren", "Grüntenstr. 19, 87544 Blaichach", "Nordstr. 2b, 87527 Sonthofen", "Allgäu, Bayern")
line("Größe (m²)", 85, 50, None, "Sonthofen: aus Exposé ergänzen", fmt=NUM)
line("Schlafplätze", 6, 5, None, "Sonthofen: ≥5 (4 Einzelbetten + 1 Boxspring)", fmt=NUM)
line("Vertragsart", "Gewerbe-Mietvertrag", "Wohnraum-Mietvertrag", "TBD", "Beide: Untervermietung explizit erlaubt")
line("Laufzeit", "3 J. fest bis 31.03.2028", "unbefristet seit 01.09.2024", "TBD", "Blaichach = höchste Planungssicherheit")
line("Kündigungsfrist", "3 Monate", "3 Monate", "TBD", "")
line("Vermieter", "Sebastian Paul (Mauerstetten)", "Hörnle GmbH (Memmingen)", "TBD", "Kaufbeuren: hat weitere Gewerbe-Objekte → Skalierungspotenzial")

# === Block 2: Einmalige Übernahmekosten (Ablöse) ===
section("Einmalige Übernahmekosten (Ablöse)")
ABLOSE_FURNI = row
line("Möbel / Küche", 2975, 5500, None, "Kaufbeuren: 2.500 netto Einbauküche; Blaichach: 5.500 VB für Möbel ~1J alt", fmt=EUR)
ABLOSE_OTHER = row
line("Sonstiges (Vermittlung etc.)", 2975, 400, None, "Kaufbeuren: 2.500 netto Reinigungsfirma-Vermittlung; Blaichach: Einrichtungsberatung", fmt=EUR)
ABLOSE_SUM = row
line("Summe Investition",
     f"=B{ABLOSE_FURNI}+B{ABLOSE_OTHER}",
     f"=C{ABLOSE_FURNI}+C{ABLOSE_OTHER}",
     f"=D{ABLOSE_FURNI}+D{ABLOSE_OTHER}",
     "Brutto inkl. 19% USt wo zutreffend", fmt=EUR, bold=True, fill=RESULT_FILL)

# === Block 3: Laufende Kosten / Monat ===
section("Laufende Kosten / Monat")
COST_RENT = row
line("Kaltmiete", 500, 1000, None, "Kaufbeuren: 50% Rabatt bis 04/2029, danach 1.000 EUR!", fmt=EUR)
COST_NK = row
line("Nebenkosten", 200, 200, None, "", fmt=EUR)
COST_FURNI = row
line("Möbel-Leasing (Lyght Living)", 204, 0, 172, "Blaichach: Möbel gekauft, kein Leasing. Sonthofen: Vertrag läuft seit 05/2025", fmt=EUR)
COST_LINEN = row
line("Wäscheservice (gesch.)", 100, 100, 100, "Schätzung — Hotel-Qualität", fmt=EUR)
COST_POWER = row
line("Strom (gesch.)", 80, 100, 80, "Blaichach: Elektroheizung → höher", fmt=EUR)
COST_CLEAN = row
line("Reinigung (gesch.)", 280, 280, 280, "70 EUR × 4 Reinigungen/Monat", fmt=EUR)
COST_SUM_M = row
line("Summe Kosten / Monat",
     f"=SUM(B{COST_RENT}:B{COST_CLEAN})",
     f"=SUM(C{COST_RENT}:C{COST_CLEAN})",
     f"=SUM(D{COST_RENT}:D{COST_CLEAN})",
     "Plattformgebühren sind im Umsatz bereits abgezogen", fmt=EUR, bold=True)
COST_SUM_Y = row
line("Summe Kosten / Jahr",
     f"=B{COST_SUM_M}*12",
     f"=C{COST_SUM_M}*12",
     f"=D{COST_SUM_M}*12",
     "", fmt=EUR, bold=True, fill=RESULT_FILL)

# === Block 4: Umsatz ===
section("Umsatz")
REV_REAL = row
line("Umsatz 2025 (real, brutto)", 8931, 29225, None, "Kaufbeuren: nur 6,5 Monate (09/25-04/26). Blaichach: voller Jahresumsatz inkl. Corporate MTB GmbH", fmt=EUR)
REV_PROJ = row
line("Umsatz Jahr (hochgerechnet)", 18000, 29225, None, "Kaufbeuren: konservativ inkl. Sommer. Sonthofen: TBD aus Exposé", fmt=EUR)
line("Auslastung", 0.53, 0.60, None, "Kaufbeuren: Sept-April real. Blaichach: gemischt (OTA + Corporate)", fmt=PCT)
line("Ø Übernachtungspreis", 107, 115, None, "Brutto", fmt=EUR)

# === Block 5: Ergebnis ===
section("Ergebnis (Brutto-Cashflow vor Steuern)")
CF_Y = row
line("Brutto-Cashflow / Jahr",
     f"=B{REV_PROJ}-B{COST_SUM_Y}",
     f"=C{REV_PROJ}-C{COST_SUM_Y}",
     f"=D{REV_PROJ}-D{COST_SUM_Y}",
     "Vor Steuern, Buchhaltung, Eigenleistung", fmt=EUR, bold=True, fill=RESULT_FILL)
CF_M = row
line("Brutto-Cashflow / Monat",
     f"=B{CF_Y}/12",
     f"=C{CF_Y}/12",
     f"=D{CF_Y}/12",
     "", fmt=EUR, bold=True, fill=RESULT_FILL)
line("Payback-Zeit Ablöse (Monate)",
     f"=IFERROR(B{ABLOSE_SUM}/B{CF_M},\"-\")",
     f"=IFERROR(C{ABLOSE_SUM}/C{CF_M},\"-\")",
     f"=IFERROR(D{ABLOSE_SUM}/D{CF_M},\"-\")",
     "Wie viele Monate bis Investition zurück?", fmt=NUM, bold=True, fill=RESULT_FILL)
line("ROI Jahr 1",
     f"=IFERROR(B{CF_Y}/B{ABLOSE_SUM},\"-\")",
     f"=IFERROR(C{CF_Y}/C{ABLOSE_SUM},\"-\")",
     f"=IFERROR(D{CF_Y}/D{ABLOSE_SUM},\"-\")",
     "Cashflow ÷ Investition", fmt=PCT, bold=True, fill=RESULT_FILL)

# === Block 6: Risiken & Notizen ===
section("Risiken & Hinweise")
line("Hauptrisiko",
     "Mietrabatt läuft 04/2029 aus → +500 EUR/Monat = -6.000 EUR/Jahr Cashflow",
     "Hohe Stromkosten (Elektroheizung) — Schätzung 100 EUR/Monat unsicher",
     "Komplette Datenlücke (Exposé nicht maschinenlesbar)",
     "", fill=RISK_FILL)
line("Datenqualität", "Mittel", "Hoch", "Niedrig", "Bewertung Datenbasis", fill=RISK_FILL)
line("Geschätzte Werte (gesch.)",
     "Wäsche, Strom, Reinigung, Sommerumsatz",
     "Wäsche, Strom, Reinigung",
     "Alle Werte außer Möbelmiete",
     "Bei Eingabe realer Werte rechnet die Tabelle automatisch neu", fill=RISK_FILL)

# Freeze pane below header
ws.freeze_panes = f"B{HEADER_ROW + 1}"

# Page setup for printing
ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE
ws.page_setup.fitToWidth = 1
ws.page_setup.fitToHeight = 1
ws.sheet_properties.pageSetUpPr.fitToPage = True
ws.print_options.horizontalCentered = True

wb.save(OUT)
print(f"Saved {OUT}")
