#!/usr/bin/env python3
"""Build classroom PDF for Lektion 1 iter2 (A4)."""
from __future__ import annotations

import sys
from pathlib import Path

import fitz

OUT = Path(__file__).resolve().parents[1] / "content/lektion-1/Lektion_01_iter2.pdf"
W, H = fitz.paper_size("a4")
ML, MR, MT, MB = 36, 36, 40, 40
CW = W - ML - MR
HEADER = "SPRINKLERPROJEKTERING 3 | LEKTION 1"
FONT, FONTB = "fbody", "fbold"
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIALB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
HQ = (
    "Vilka uppgifter behöver vi ha innan projekteringen kan börja, och hur "
    "dokumenterar vi det som är känt, saknas eller behöver kontrolleras?"
)
_FONT_CACHE: dict[bool, fitz.Font] = {}


def measure(s: str, size: float, bold: bool = False) -> float:
    if bold not in _FONT_CACHE:
        _FONT_CACHE[bold] = fitz.Font(fontfile=ARIALB if bold else ARIAL)
    return _FONT_CACHE[bold].text_length(s, fontsize=size)


def new_page(doc: fitz.Document) -> fitz.Page:
    page = doc.new_page(width=W, height=H)
    page.insert_font(fontname=FONT, fontfile=ARIAL)
    page.insert_font(fontname=FONTB, fontfile=ARIALB)
    return page


def header_footer(page: fitz.Page, n: int, total: int) -> None:
    page.insert_font(fontname=FONT, fontfile=ARIAL)
    page.insert_font(fontname=FONTB, fontfile=ARIALB)
    page.insert_text((ML, 24), HEADER, fontsize=8, fontname=FONTB, color=(0.15, 0.15, 0.15))
    page.draw_line((ML, 28), (W - MR, 28), color=(0.7, 0.7, 0.7), width=0.5)
    page.insert_text((W - MR - 50, H - 22), f"Sida {n}", fontsize=8, fontname=FONT, color=(0.3, 0.3, 0.3))


def y0() -> float:
    return MT + 8


def wrap(page, y, s, *, size=9.5, bold=False, color=(0, 0, 0), indent=0.0, leading=None):
    font = FONTB if bold else FONT
    if leading is None:
        leading = size + 3.2
    x0 = ML + indent
    max_w = CW - indent
    words = s.split()
    line = ""
    for w in words:
        trial = (line + " " + w).strip()
        if measure(trial, size, bold) <= max_w:
            line = trial
        else:
            if line:
                page.insert_text((x0, y + size), line, fontsize=size, fontname=font, color=color)
                y += leading
            line = w
            while measure(line, size, bold) > max_w:
                cut = len(line)
                while cut > 1 and measure(line[:cut], size, bold) > max_w:
                    cut -= 1
                page.insert_text((x0, y + size), line[:cut], fontsize=size, fontname=font, color=color)
                y += leading
                line = line[cut:]
    if line:
        page.insert_text((x0, y + size), line, fontsize=size, fontname=font, color=color)
        y += leading
    return y


def bullet(page, y, s, *, size=9.5, indent=8.0):
    page.insert_text((ML + indent, y + size), "•", fontsize=size, fontname=FONT)
    return wrap(page, y, s, size=size, indent=indent + 12)


def h1(page, y, s):
    return wrap(page, y, s, size=16, bold=True, leading=20)


def h2(page, y, s):
    return wrap(page, y, s, size=12, bold=True, leading=16)


def h3(page, y, s):
    return wrap(page, y, s, size=10.5, bold=True, leading=14)


def answer_line(page, y, label=""):
    if label:
        y = wrap(page, y, label, size=9, bold=True)
    page.draw_line((ML + 8, y + 14), (W - MR, y + 14), color=(0.55, 0.55, 0.55), width=0.6)
    return y + 18


def table(page, y, headers, rows, col_w, size=8.5):
    def cell_lines(text, width):
        words = text.split()
        lines, cur = [], ""
        for w in words:
            t = (cur + " " + w).strip()
            if measure(t, size, False) <= width - 6:
                cur = t
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines or [""]

    row_h = size + 6
    page.draw_rect(fitz.Rect(ML, y, W - MR, y + row_h + 2), color=(0.92, 0.92, 0.92), fill=(0.92, 0.92, 0.92))
    x = ML
    for i, h in enumerate(headers):
        page.insert_text((x + 3, y + size + 2), h, fontsize=size, fontname=FONTB)
        x += col_w[i]
    y += row_h + 4
    for row in rows:
        lines_per = [cell_lines(c, col_w[i]) for i, c in enumerate(row)]
        nlines = max(len(L) for L in lines_per)
        rh = nlines * (size + 2) + 4
        if y + rh > H - MB - 10:
            break
        page.draw_rect(fitz.Rect(ML, y - 2, W - MR, y + rh - 2), color=(0.85, 0.85, 0.85), width=0.4)
        x = ML
        for i, c in enumerate(row):
            yy = y
            for ln in lines_per[i]:
                page.insert_text((x + 3, yy + size), ln, fontsize=size, fontname=FONT)
                yy += size + 2
            x += col_w[i]
        y += rh
    return y + 4


def build() -> Path:
    doc = fitz.open()

    # PAGE 1
    p = new_page(doc)
    y = y0()
    y = h1(p, y, "LEKTION 1")
    y = wrap(p, y, "Projektstart och projekteringsförutsättningar", size=13, bold=True, leading=17)
    y = wrap(p, y, "Innan vi börjar rita sprinkler – vilka uppgifter behövs?", size=10, color=(0.25, 0.25, 0.25))
    y += 4
    y = table(
        p,
        y,
        ["LEKTIONSTID", "FÖRBEREDELSE", "ARBETSSÄTT"],
        [["08.30–12.30", "Orientering + kap. 1, 3 och 4", "Läs – hitta – diskutera – tillämpa"]],
        [CW * 0.22, CW * 0.40, CW * 0.38],
        size=9,
    )
    y += 2
    y = wrap(p, y, "Lektionens huvudfråga:", size=10, bold=True)
    y = wrap(p, y, HQ, size=10.5, bold=True)
    y += 3
    y = wrap(
        p,
        y,
        "Du ska inte börja med att placera sprinkler eller välja tekniska lösningar. Först: förstå kursen och kursprojektet, kontrollera underlag, upptäcka vad som saknas och formulera rätt frågor.",
        size=9.5,
    )
    y += 2
    y = h3(p, y, "Kursen i korthet")
    for b in [
        "Lektion 1–7: regelverk och projekteringsförutsättningar (samma lager-kontorsprojekt).",
        "Lektion 8–12: praktisk projektering i Revit/MagiCAD (examination).",
        "Elevleveranser L1–7 är formativa — inte separat examination.",
    ]:
        y = bullet(p, y, b, size=9)
    y += 2
    y = h3(p, y, "Efter lektionen ska du kunna")
    for g in [
        "förstå att projektering börjar med kravbild, underlag och förutsättningar",
        "skilja mellan känt, saknat, antagande, fråga och beslut",
        "hitta information i orienteringen samt kapitel 1, 3 och 4",
        "formulera tydliga frågor till beställare, projektör eller kravställare",
        "dokumentera startläge i frågelista + enkelt projekterings-PM",
        "identifiera brist i underlag och lämplig åtgärd (utan att godkänna avvikelse)",
    ]:
        y = bullet(p, y, g, size=9)
    y += 2
    y = h3(p, y, "Lärandemål (exakt källa i original/kursbeskrivning)")
    y = wrap(p, y, "Från originallektion — lektionen behandlar:", size=9, bold=True)
    for g in [
        "1. Förstå hur teoretiska och praktiska aspekter samverkar genom hela projekteringskedjan – från riskanalys till färdig lösning.",
        "4. Känna till krav och praxis för certifiering, kvalitetssäkring och dokumentation i avancerade projekt.",
        "8. Granska projekt utifrån regelverk och certifieringskrav, identifiera avvikelser och vidta åtgärder för att säkerställa efterlevnad.",
    ]:
        y = wrap(p, y, g, size=8.2)
    y += 2
    y = wrap(p, y, "Från kursbeskrivning — L1 bidrar särskilt till:", size=9, bold=True)
    for g in [
        "använda SBF 120:9 och SS-EN 12845 tillsammans",
        "hitta relevanta krav, tabeller och bilagor",
        "skilja mellan känd information, antaganden och saknade uppgifter",
    ]:
        y = bullet(p, y, g, size=8.2)
    y += 2
    y = wrap(
        p,
        y,
        "Obs: Fullständig kursplan med nio numrerade mål saknas i repo — se kvarstaende-fragor.md.",
        size=8,
        bold=True,
    )
    y += 3
    y = h3(p, y, "Före lektionen — läsguide")
    y = table(
        p,
        y,
        ["Läsning", "Leta särskilt efter"],
        [
            ["Orienteringen", "Roll, ansvar, varför sprinkler"],
            ["Kap 1 Omfattning", "SBF + EN tillsammans; SBF-ruta"],
            ["Kap 3 Termer", "Kravställare, sektion, riskklass, verkningsyta"],
            ["Kap 4", "4.1–4.3; 4.4.5; 4.5 behörighet och granskning"],
        ],
        [CW * 0.32, CW * 0.68],
        size=8.2,
    )

    # PAGE 2 schema + begrepp
    p = new_page(doc)
    y = y0()
    y = h2(p, y, "Schema 08.30–12.30 (hård gate)")
    y = wrap(p, y, "Pauser = 5 min. Handledning sist = 30 min. Minska omfattning hellre än tempo.", size=9, bold=True)
    y = table(
        p,
        y,
        ["Tid", "Moment", "Vad vi gör"],
        [
            ["08.30–08.45", "Start + kursintro", "Huvudfråga, L1–7/L8–12, arbetsgång"],
            ["08.45–09.15", "Quiz + genomgång", "Repetera läsning (inte examination)"],
            ["09.15–09.20", "Paus 5 min", ""],
            ["09.20–09.40", "Hitta tillsammans", "Innehållsförteckning, kap 1/3/4, SBF vs EN"],
            ["09.40–10.25", "Gruppövning", "Fyra hinkar + case"],
            ["10.25–10.30", "Paus 5 min", ""],
            ["10.30–11.10", "Redovisning", "Gemensamma hinkar + frågor"],
            ["11.10–11.40", "Elevleverans", "Frågelista + projekterings-PM"],
            ["11.40–12.00", "Summering + exit", "Besvara huvudfrågan"],
            ["12.00–12.30", "Handledning 30 min", "Stöd och färdigställande"],
        ],
        [CW * 0.18, CW * 0.28, CW * 0.54],
        size=8.2,
    )
    y += 2
    y = h3(p, y, "Så arbetar vi")
    for s in [
        "Läs – använd förberedelsen",
        "Hitta – kapitel, punkt, tabell, bilaga",
        "Diskutera – jämför tolkningar",
        "Tillämpa – i kursprojektet",
        "Dokumentera – känt, saknat, antagande, fråga",
    ]:
        y = bullet(p, y, s, size=9)
    y += 3
    y = h3(p, y, "Begrepp")
    y = table(
        p,
        y,
        ["Begrepp", "Förklaring", "Exempel"],
        [
            ["Känt", "Kontrollerbart i underlaget", "Planritning: lager + kontor"],
            ["Saknas", "Behövs men finns inte", "Inget tryck/flöde"],
            ["Antagande", "Tillfälligt, måste kontrolleras", "Lastzon kan vara frostutsatt"],
            ["Fråga", "Skickas för att få fakta", "Finns kapacitetsprov?"],
            ["Preliminär bedömning", "Tillfällig tolkning, inte beslut", "Mer underlag behövs innan riskklass"],
            ["Beslut", "Fastställt underlag", "Brandskyddsbeskrivning anger sprinkler"],
        ],
        [CW * 0.22, CW * 0.38, CW * 0.40],
        size=8,
    )
    y += 2
    y = wrap(
        p,
        y,
        "Brister dokumenteras och åtgärdas. Avvikelser godkänns endast av kravställare. Eleven godkänner inte avvikelser.",
        size=9,
        bold=True,
    )
    y += 3
    y = h3(p, y, "Primära regelverk")
    y = bullet(p, y, "SBF 120:9 — Sprinklersystem", size=9)
    y = bullet(p, y, "SS-EN 12845:2015+A1:2020", size=9)
    y = wrap(p, y, "Inte primär norm: NFPA 13, SBN 2002:19.", size=9, bold=True)

    # PAGE 3 quiz
    p = new_page(doc)
    y = y0()
    y = h2(p, y, "08.45–09.15 | Quiz")
    y = wrap(p, y, "Repetera läsning — inte examination. Svara enskilt eller i par.", size=9.5)
    y += 3
    y = h3(p, y, "Frågor (skriv svar)")
    qs = [
        "1. Vad är lektionens huvudfråga?",
        "2. Ska ni i L1 börja placera sprinkler? Motivera.",
        "3. Vilka två regelverk används tillsammans?",
        "4. Vad visar en SBF-ruta gentemot SS-EN 12845?",
        "5. Exempel på känt respektive saknas?",
        "6. Skillnad antagande och beslut?",
        "7. Vem fastställer riskklass enligt SBF 4.2 (grundnivå)?",
        "8. Varför räcker inte bara planritningar?",
        "9. Syftet med oberoende projekteringsgranskning?",
        "10. Får eleven godkänna en avvikelse?",
    ]
    for q in qs:
        y = wrap(p, y, q, size=9.5, bold=True)
        y = answer_line(p, y)
        y += 1
    y += 3
    y = h3(p, y, "Facit (efter genomgång)")
    for f in [
        "1. " + HQ,
        "2. Nej — först uppgifter, underlag, frågor.",
        "3. SBF 120:9 och SS-EN 12845.",
        "4. Kompletterar, ersätter/ändrar eller tillför krav.",
        "5. Känt = i underlag; saknas = behövs men finns inte.",
        "6. Antagande verifieras; beslut är fastställt.",
        "7. Kravställaren.",
        "8. Geometri ≠ hela kravbilden.",
        "9. Brister hittas av någon som inte projekterat.",
        "10. Nej.",
    ]:
        y = wrap(p, y, f, size=8.2)

    # PAGE 4 hitta + case
    p = new_page(doc)
    y = y0()
    y = h2(p, y, "09.20–09.40 | Hitta tillsammans")
    y = wrap(p, y, "Kort lärarledd övning. Mål: uppbyggnad och igenkänning — inte full genomgång.", size=9)
    y = table(
        p,
        y,
        ["Vi tränar", "Öppna här", "Känna igen"],
        [
            ["Innehållsförteckning", "Början", "Var kap 1, 3, 4 ligger"],
            ["Omfattning", "Kap 1", "Vad som omfattas"],
            ["SBF-ruta", "Kap 1 SBF-ruta", "Kompletterar/ersätter/tillför"],
            ["Kravställare", "3.13", "Definition och roll"],
            ["Kontakt kravställare", "4.2", "Tidigt; riskklass"],
            ["Underlag tidigt", "4.3", "Minsta information"],
            ["Behörighet", "4.4.5", "Vem projekterar/ansvarar"],
            ["Granskning", "4.5.1/3/4", "Varför och hur brister"],
        ],
        [CW * 0.28, CW * 0.28, CW * 0.44],
        size=8,
    )
    y += 4
    y = h2(p, y, "09.40–10.25 | Gruppövning: fyra hinkar")
    y = wrap(
        p,
        y,
        "Case: ny lager- och kontorsbyggnad ca 12 000 m². Lokal A/B, kontor/personal/teknik, undertak i delar, öppet tak i lager, kylrum, risk för minusgrader, sprinklercentral. Beställare skickat planritningar och vill starta ritning direkt. Inga andra handlingar.",
        size=9,
    )
    y += 2
    y = wrap(p, y, "Avgränsning: inte fastställa riskklass, systemtyp, dimensionering eller färdig lösning.", size=9, bold=True)
    y += 3
    y = h3(p, y, "Sortera i fyra hinkar")
    y = table(
        p,
        y,
        ["Hink", "Uppgift"],
        [
            ["1. Detta vet vi", "Fakta som framgår av underlaget"],
            ["2. Detta saknas", "Behövs men finns inte (stöd 4.3)"],
            ["3. Möjligt antagande", "Tillfälligt — måste kontrolleras"],
            ["4. Måste bli fråga", "Tydlig fråga till rätt mottagare"],
        ],
        [CW * 0.32, CW * 0.68],
        size=9,
    )
    y += 2
    for b in [
        "Minst en brist mot underlag (4.3) + åtgärd (fråga/begär handling).",
        "Minst tre tydliga frågor (vad + till vem + varför).",
        "Minst ett dokumenterat antagande med kontrollväg.",
        "Börja fylla projekterings-PM.",
    ]:
        y = bullet(p, y, b, size=9)

    # PAGE 5 redovisning + leverans start
    p = new_page(doc)
    y = y0()
    y = h2(p, y, "10.30–11.10 | Redovisning")
    y = wrap(p, y, "Grupper redovisar kort per hink. Skriv klassens gemensamma slutsatser.", size=9.5)
    y = table(
        p,
        y,
        ["Hink / område", "Klassens slutsats"],
        [
            ["Vet vi", ""],
            ["Saknas", ""],
            ["Antaganden", ""],
            ["Frågor", ""],
            ["Huvudfrågan", ""],
        ],
        [CW * 0.28, CW * 0.72],
        size=9,
    )
    y += 6
    y = h2(p, y, "11.10–11.40 | Elevleverans")
    y = wrap(p, y, "Formativ. Används i lektion 2–7. Inte examination.", size=9.5, bold=True)
    y += 2
    y = h3(p, y, "1. Frågelista")
    y = table(
        p,
        y,
        ["#", "Fråga", "Till vem", "Varför", "Status"],
        [[str(i), "", "", "", "öppen"] for i in range(1, 6)],
        [CW * 0.06, CW * 0.34, CW * 0.18, CW * 0.28, CW * 0.14],
        size=8,
    )
    y += 4
    y = h3(p, y, "2. Enkelt projekterings-PM — fyll i")
    fields = [
        "Projektnamn: Ny lager- och kontorsbyggnad, ca 12 000 m²",
        "Datum: ____________________    Dokumentstatus: Utkast L1 startläge",
        "Övergripande omfattning:",
        "Tillgängliga underlag:",
        "Kända förutsättningar:",
        "Saknade uppgifter:",
        "Antaganden (+ hur kontrolleras):",
        "Frågor / ansvarig per fråga:",
        "Slutsats huvudfråga:",
        "Nästa steg inför L2 (utan L2-beslut nu):",
    ]
    for f in fields:
        y = answer_line(p, y, f)
    y += 4
    y = wrap(p, y, "Slutsats:", size=9.5, bold=True)
    for c in [
        "[ ] Tillräckligt underlag för fullständig projektering och tekniska beslut.",
        "[ ] Kan granska/förbereda; flera tekniska beslut måste vänta.",
        "[ ] Kan inte påbörjas utan mer underlag.",
    ]:
        y = wrap(p, y, c, size=9)

    # PAGE 6 exit + takeaways
    p = new_page(doc)
    y = y0()
    y = h2(p, y, "11.40–12.00 | Summering och exit ticket")
    y = wrap(p, y, "Besvara huvudfrågan gemensamt. Sammanfatta arbetssätt vid ofullständigt underlag.", size=9.5)
    y += 3
    y = h3(p, y, "Exit ticket (1–2 meningar)")
    y = wrap(p, y, HQ, size=9.5, bold=True)
    y += 4
    for _ in range(4):
        p.draw_line((ML, y + 14), (W - MR, y + 14), color=(0.55, 0.55, 0.55), width=0.6)
        y += 20
    y += 6
    y = h2(p, y, "12.00–12.30 | Handledning (30 min)")
    for b in [
        "frågor om case och fyra hinkar",
        "hitta i regelverket",
        "förbättra frågelista och PM",
        "färdigställa exit ticket",
    ]:
        y = bullet(p, y, b, size=9.5)
    y += 6
    y = h2(p, y, "Det viktigaste")
    for b in [
        "Börja med uppgifter och dokumentation — inte sprinklerplacering.",
        "SBF 120:9 och SS-EN 12845 tillsammans; SBF-ruta kan komplettera/ändra/tillföra.",
        "Sortera: känt · saknat · antagande · fråga (beslut endast om fastställt).",
        "4.2 kravställare tidigt; 4.3 underlag i tidigt skede.",
        "Gissa inte — dokumentera osäkerhet och lyft frågan.",
        "Eleven godkänner inte avvikelser.",
        "Spara frågelista + PM till lektion 2–7.",
        "Nästa (progression): L2 omfattning kap 5.",
    ]:
        y = bullet(p, y, b, size=9)
    y += 4
    y = wrap(p, y, "Arbetsprincip: Läs – hitta – diskutera – tillämpa – dokumentera.", size=9.5, bold=True)

    # PAGE 7 teacher + sources
    p = new_page(doc)
    y = y0()
    y = h2(p, y, "Bilaga A — Lärarhandledning")
    for b in [
        "Regelverk på skärm; case 12 000 m²; quiz; tavla med fyra hinkar.",
        "Håll tidbox. Halkar ni: korta redovisning, inte mer tempo.",
        "Stoppa riskklass/system/Revit-diskussioner — senare lektioner.",
    ]:
        y = bullet(p, y, b, size=9)
    y += 2
    y = table(
        p,
        y,
        ["Elevtanke", "Riktning"],
        [
            ["Rita sprinkler idag", "Nej — uppgifter och dokumentation"],
            ["Planritning räcker", "Nej — 4.3"],
            ["Anta och kör", "Dokumentera och verifiera"],
            ["Sätt riskklass nu", "L3 — endast identifiera saknat"],
            ["Godkänn avvikelse", "Endast kravställare"],
        ],
        [CW * 0.40, CW * 0.60],
        size=8.5,
    )
    y += 4
    y = h2(p, y, "Bilaga B — Källor")
    y = wrap(p, y, "Primärt: SBF 120:9 + SS-EN 12845:2015+A1:2020.", size=9.5, bold=True)
    y = wrap(p, y, "Kurs: kursbeskrivning; originallektion sources/lektion-01-original.pdf (skrivs inte över).", size=9)
    y = wrap(p, y, "Inte primär: NFPA 13; SBN 2002:19.", size=9, bold=True)
    y += 4
    y = h3(p, y, "Ändringar vs original (minimal diff)")
    for b in [
        "Canonical huvudfråga (course-owner).",
        "Full quiz + facit (original tom).",
        "Fyra hinkar + PM-fältlista.",
        "Tid: pauser 5 min, handledning 30 min sist.",
        "Kursintro formativ vs examination.",
    ]:
        y = bullet(p, y, b, size=9)

    # PAGE 8 blank-ish PM lines extra if needed - fill with exempel notes
    p = new_page(doc)
    y = y0()
    y = h2(p, y, "Bilaga C — Exempel (vägledning, inte facit)")
    y = h3(p, y, "Exempel frågor")
    for b in [
        "Finns brandskyddsbeskrivning som anger sprinkleromfattning? (beställare/kravställare)",
        "Finns aktuellt kapacitetsprov tryck/flöde? (beställare/VA)",
        "Vem är kravställare och behörig projektör? (beställare)",
    ]:
        y = bullet(p, y, b, size=9)
    y += 3
    y = h3(p, y, "Exempel känt / saknas / antagande")
    y = wrap(p, y, "Känt: lager+kontor ca 12 000 m²; endast planritningar lämnade.", size=9)
    y = wrap(p, y, "Saknas: brandskyddsbeskrivning, tryck/flöde, lagringsdata (L3).", size=9)
    y = wrap(p, y, "Antagande: lastzon kan vara frostutsatt — verifieras, ingen slutlig lösning i L1.", size=9)
    y += 4
    y = wrap(
        p,
        y,
        "Fullständiga exempel: se content/lektion-1/exempel-fragelista.md och exempel-projekterings-pm.md.",
        size=9,
        bold=True,
    )

    total = doc.page_count
    for i in range(total):
        header_footer(doc[i], i + 1, total)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT, garbage=4, deflate=True)
    doc.close()
    return OUT


if __name__ == "__main__":
    path = build()
    print(path)
    d = fitz.open(path)
    print(f"pages={d.page_count} size={path.stat().st_size}")
    d.close()
