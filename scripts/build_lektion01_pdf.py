#!/usr/bin/env python3
"""Build dense classroom PDF for Lektion 1 (A4, parity with original structure)."""
from __future__ import annotations

import sys
from pathlib import Path

import fitz

OUT = Path(__file__).resolve().parents[1] / "content/lektion-1/Lektion_01_v1.1.pdf"
W, H = fitz.paper_size("a4")  # 595.28 x 841.89
ML, MR, MT, MB = 36, 36, 40, 40
CW = W - ML - MR
HEADER = "SPRINKLERPROJEKTERING 3 | LEKTION 1"
FONT = "fbody"
FONTB = "fbold"
ARIAL = "/System/Library/Fonts/Supplemental/Arial.ttf"
ARIALB = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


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


def y_start() -> float:
    return MT + 8


def text(
    page: fitz.Page,
    y: float,
    s: str,
    *,
    size: float = 9.5,
    bold: bool = False,
    color=(0, 0, 0),
    indent: float = 0,
) -> float:
    font = FONTB if bold else FONT
    rect = fitz.Rect(ML + indent, y, W - MR, H - MB)
    rc = page.insert_textbox(rect, s, fontsize=size, fontname=font, color=color, align=fitz.TEXT_ALIGN_LEFT)
    # insert_textbox returns unused height (negative if overflow)
    used = rect.height - rc if rc >= 0 else rect.height
    # measure more reliably with text length estimate
    tw = fitz.get_text_length(s, fontsize=size, fontname=font)
    lines = max(1, int(tw / (CW - indent)) + (1 if tw % (CW - indent) else 0))
    # re-insert with enough height using textwriter-like wrap
    return y + lines * (size + 3)


_FONT_CACHE: dict[bool, fitz.Font] = {}


def measure(s: str, size: float, bold: bool = False) -> float:
    if bold not in _FONT_CACHE:
        _FONT_CACHE[bold] = fitz.Font(fontfile=ARIALB if bold else ARIAL)
    return _FONT_CACHE[bold].text_length(s, fontsize=size)


def wrap_insert(page: fitz.Page, y: float, s: str, *, size=9.5, bold=False, color=(0, 0, 0), indent=0.0, leading=None) -> float:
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


def bullet(page: fitz.Page, y: float, s: str, *, size=9.5, indent=8.0) -> float:
    page.insert_text((ML + indent, y + size), "•", fontsize=size, fontname=FONT)
    return wrap_insert(page, y, s, size=size, indent=indent + 12)


def h1(page: fitz.Page, y: float, s: str) -> float:
    return wrap_insert(page, y, s, size=16, bold=True, leading=20)


def h2(page: fitz.Page, y: float, s: str) -> float:
    return wrap_insert(page, y, s, size=12, bold=True, leading=16)


def h3(page: fitz.Page, y: float, s: str) -> float:
    return wrap_insert(page, y, s, size=10.5, bold=True, leading=14)


def rule(page: fitz.Page, y: float) -> float:
    page.draw_line((ML, y + 2), (W - MR, y + 2), color=(0.75, 0.75, 0.75), width=0.6)
    return y + 8


def table(page: fitz.Page, y: float, headers: list[str], rows: list[list[str]], col_w: list[float], size=8.5) -> float:
    # header
    x = ML
    row_h = size + 6
    # measure max lines per row
    def cell_lines(text: str, width: float) -> list[str]:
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

    # header background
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
        x = ML
        # light grid
        page.draw_rect(fitz.Rect(ML, y - 2, W - MR, y + rh - 2), color=(0.85, 0.85, 0.85), width=0.4)
        for i, c in enumerate(row):
            yy = y
            for ln in lines_per[i]:
                page.insert_text((x + 3, yy + size), ln, fontsize=size, fontname=FONT)
                yy += size + 2
            x += col_w[i]
        y += rh
    return y + 4


def answer_line(page: fitz.Page, y: float, label: str = "") -> float:
    if label:
        y = wrap_insert(page, y, label, size=9, bold=True)
    page.draw_line((ML + 8, y + 14), (W - MR, y + 14), color=(0.55, 0.55, 0.55), width=0.6)
    return y + 18


def build() -> Path:
    doc = fitz.open()
    pages: list[fitz.Page] = []

    # -------- PAGE 1 --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h1(p, y, "LEKTION 1")
    y = wrap_insert(p, y, "Att starta ett sprinklerprojekt", size=14, bold=True, leading=18)
    y = wrap_insert(p, y, "Innan vi börjar rita sprinkler – vad måste vi veta?", size=10.5, color=(0.2, 0.2, 0.2))
    y += 6
    y = table(
        p,
        y,
        ["LEKTIONSTID", "FÖRBEREDELSE", "ARBETSSÄTT"],
        [["08.30–12.30", "Orientering + kap. 1, 3 och 4", "Läs – hitta – diskutera – tillämpa"]],
        [CW * 0.22, CW * 0.40, CW * 0.38],
        size=9,
    )
    y += 4
    y = wrap_insert(
        p,
        y,
        "Lektionens huvudfråga: Kan vi starta sprinklerprojekteringen med det underlag vi har?",
        size=10.5,
        bold=True,
    )
    y += 4
    y = wrap_insert(
        p,
        y,
        "Den här lektionen handlar om hur ett sprinklerprojekt startar. Du ska inte börja med att placera sprinkler, rita rör eller välja tekniska lösningar. Först ska du förstå projektets förutsättningar, kontrollera vilket underlag som finns, upptäcka vad som saknas och formulera rätt frågor.",
        size=9.5,
    )
    y += 4
    y = h3(p, y, "Efter lektionen ska du kunna")
    goals = [
        "förstå att sprinklerprojektering börjar med kravbild, underlag och projektförutsättningar",
        "skilja mellan känd information, saknad information, antaganden, frågor och beslut",
        "hitta grundläggande information i orienteringen samt kapitel 1, 3 och 4",
        "formulera tydliga frågor till beställaren eller projektgruppen",
        "bedöma vad som kan påbörjas och vilka beslut som måste vänta",
        "dokumentera projektets startläge och lyfta osäkra frågor vidare",
        "på en grundläggande nivå beskriva vem som ansvarar för projekteringen och varför projekteringsgranskning genomförs",
        "identifiera en brist i projektunderlaget mot regelverket och formulera en lämplig åtgärd",
    ]
    for g in goals:
        y = bullet(p, y, g, size=9)
    y += 4
    y = h3(p, y, "Före lektionen")
    y = wrap_insert(
        p,
        y,
        "Läs de angivna delarna innan lektionen (ca 45–60 min). Du behöver inte förstå eller minnas allt. Målet är överblick, känna igen begrepp och kunna hitta tillbaka under lektionen.",
        size=9,
    )
    y += 2
    y = table(
        p,
        y,
        ["Läsning", "Det här ska du särskilt leta efter"],
        [
            ["Orienteringen", "Varför sprinkler installeras, roll i brandskyddet, övergripande ansvar"],
            ["Kapitel 1 – Omfattning", "Vad regelverket omfattar; SBF 120:9 tillsammans med SS-EN 12845"],
            ["Kapitel 3 – Termer", "Kravställare, sprinklercentral, sprinklersektion, riskklass, verkningsyta"],
            ["Kapitel 4 – Kontrakt/dokumentation", "Fokus 4.1–4.3; översikt 4.4.5 och 4.5 (behörighet, ansvar, granskning)"],
        ],
        [CW * 0.34, CW * 0.66],
        size=8.5,
    )
    y += 2
    y = h3(p, y, "Frågor att fundera på inför lektionen")
    for q in [
        "Vilka uppgifter behöver en sprinklerprojektör innan ritningsarbetet börjar?",
        "Räcker det att bara ha en planritning? Varför eller varför inte?",
        "Vad kan gå fel om projektören antar saker för tidigt?",
        "Vad bör projektören göra när viktig information saknas?",
        "Varför bör projekteringen granskas av någon som inte själv har utfört den?",
    ]:
        y = bullet(p, y, q, size=9)

    # -------- PAGE 2 --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h2(p, y, "Schema för lektionen")
    y = table(
        p,
        y,
        ["Tid", "Moment", "Vad vi gör"],
        [
            ["08.30–08.40", "Start och introduktion", "Huvudfråga och arbetsgång"],
            ["08.40–09.15", "Quiz och gemensam genomgång", "Repetera läsningen och diskutera svaren"],
            ["09.15–09.20", "Kort paus", "Fem minuter"],
            ["09.20–09.35", "Hitta tillsammans i regelverket", "Läraren visar kapitel 1, 3 och 4"],
            ["09.35–10.20", "Gruppövning steg för steg", "Granska kursprojektet med stöd av regelverket"],
            ["10.20–11.05", "Redovisning och sammanställning", "Svar in i klassens gemensamma projektsammanställning"],
            ["11.05–11.10", "Kort paus", "Fem minuter"],
            ["11.10–11.40", "Elevleverans", "Dokumentera startläge (sammanställning + kort PM)"],
            ["11.40–12.00", "Summering och exit ticket", "Besvara huvudfrågan och avsluta"],
            ["12.00–12.30", "Handledning", "Frågor, stöd och färdigställande"],
        ],
        [CW * 0.18, CW * 0.34, CW * 0.48],
        size=8.5,
    )
    y += 2
    y = h3(p, y, "Så arbetar vi under lektionen")
    for s in [
        "Läs – använd det du förberett före lektionen",
        "Hitta – rätt kapitel, punkt, tabell, figur eller definition",
        "Diskutera – jämför hur ni tolkar informationen",
        "Tillämpa – använd reglerna i det gemensamma projektet",
        "Dokumentera – skriv vad ni vet, vad som saknas och vad som måste följas upp",
    ]:
        y = bullet(p, y, s, size=9)
    y += 4
    y = h3(p, y, "Fem viktiga begrepp")
    y = table(
        p,
        y,
        ["Begrepp", "Enkel förklaring", "Exempel"],
        [
            ["Känt", "Något vi faktiskt vet och kan kontrollera i underlaget", "Planritningen visar att byggnaden har två våningar"],
            ["Saknas", "Något vi behöver veta men ännu inte har fått", "Ingen uppgift om tillgängligt tryck och flöde"],
            ["Antagande", "Något vi tillfälligt utgår från och måste kontrollera", "Vi antar tills vidare att lastzonen är frostutsatt"],
            ["Fråga", "Det vi skickar för att få fakta (öppet)", "Finns aktuellt kapacitetsprov för sprinkleranslutningen?"],
            ["Beslut", "Något som är fastställt och får ligga till grund för projekteringen", "Brandskyddsbeskrivningen anger att hela byggnaden ska sprinklas"],
        ],
        [CW * 0.16, CW * 0.42, CW * 0.42],
        size=8.2,
    )
    y += 2
    y = wrap_insert(
        p,
        y,
        "Viktigt om brister och avvikelser: Saknat eller otillräckligt underlag kan vara en brist som ska dokumenteras och åtgärdas. En avvikelse från regelverket ska utredas, dokumenteras och godkännas av berörd kravställare. Eleven ska inte själv besluta om eller godkänna en avvikelse.",
        size=9,
        bold=True,
    )
    y += 2
    y = wrap_insert(
        p,
        y,
        "Fråga vs beslut: En fråga är öppen. Ett beslut är stängt/fastställt. Skriv inte ”beslut” om ni bara gissar.",
        size=9,
    )
    y += 4
    y = h3(p, y, "Primära regelverk (endast)")
    y = bullet(p, y, "SBF 120:9 — Sprinklersystem (Brandskyddsföreningen)", size=9)
    y = bullet(p, y, "SS-EN 12845:2015+A1:2020 — Automatic sprinkler systems", size=9)
    y = wrap_insert(p, y, "Använd inte NFPA 13 eller SBN 2002:19 som primär norm i denna kurs.", size=9, bold=True)

    # -------- PAGE 3 QUIZ --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h2(p, y, "08.40–09.15 | Quiz")
    y = wrap_insert(
        p,
        y,
        "Syfte: repetera förberedelseläsningen — inte utantillkunskap. Svara enskilt eller i par (Kahoot eller på papper).",
        size=9.5,
    )
    y += 4
    y = h3(p, y, "Frågor (skriv svar)")
    questions = [
        "1. Vad är lektionens huvudfråga?",
        "2. Ska ni i Lektion 1 börja placera sprinkler på ritning? Motivera kort.",
        "3. Vilka två regelverk används tillsammans i kursen?",
        "4. Vad visar en SBF-ruta i förhållande till SS-EN 12845-texten?",
        "5. Ge ett exempel på information som är känt respektive saknas.",
        "6. Vad är skillnaden mellan antagande och beslut?",
        "7. Vem fastställer riskklassificeringen enligt SBF-texten i 4.2 (på grundläggande nivå)?",
        "8. Varför räcker inte bara planritningar innan färdig projektering?",
        "9. Vad är syftet med oberoende projekteringsgranskning?",
        "10. Får eleven godkänna en avvikelse från regelverket?",
    ]
    for q in questions:
        y = wrap_insert(p, y, q, size=9.5, bold=True)
        y = answer_line(p, y)
        y += 2
    y += 4
    y = h3(p, y, "Facit / lärarnyckel (efter genomgång)")
    facit = [
        "1. Kan vi starta sprinklerprojekteringen med det underlag vi har?",
        "2. Nej — först kravbild, underlag, saknat och frågor (inte sprinklerplacering).",
        "3. SBF 120:9 och SS-EN 12845.",
        "4. Markering för kompletterande, ersättande eller tillkommande krav utöver standardtexten.",
        "5. Känt = kontrollerbart i underlag; saknas = behövs men finns inte ännu.",
        "6. Antagande = tillfälligt och ska verifieras; beslut = fastställt underlag.",
        "7. Kravställaren (kontaktas tidigt; fastställer riskklass enligt SBF 4.2).",
        "8. Planritning ger geometri, inte hela kravbilden (tryck/flöde, gods, frost m.m.).",
        "9. Hitta brister genom granskning av någon som inte själv projekterat.",
        "10. Nej.",
    ]
    for f in facit:
        y = wrap_insert(p, y, f, size=8.5)

    # -------- PAGE 4 HITTA + CASE --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h2(p, y, "09.20–09.35 | Hitta tillsammans i regelverket")
    y = wrap_insert(
        p,
        y,
        "Lärarledd övning. Läraren visar regelverket; klassen följer en rad i taget. Mål: visuell igenkänning — hitta tillbaka, inte kunna texten utantill.",
        size=9,
    )
    y += 2
    y = table(
        p,
        y,
        ["Vi hittar tillsammans", "Öppna här", "Det vi ska känna igen"],
        [
            ["Vad regelverket omfattar", "Kapitel 1 – Omfattning", "System/arbeten som omfattas av standarden och SBF 120"],
            ["Hur SBF-texten ska läsas", "SBF-rutan i kapitel 1", "Kompletterar / ersätter / tillkommande krav"],
            ["Definitionen av kravställare", "Kapitel 3, def. 3.13", "Vem som kan vara kravställare och vilken roll"],
            ["När kravställaren ska kontaktas", "4.2", "Tidigt; rådfrågas när riskklass fastställs"],
            ["Underlag i ett tidigt skede", "4.3", "Minsta information i förberedande/bedömande skede"],
            ["Behörighet och ansvar", "4.4.5", "Vem får projektera; ansvar; kvalitetssäkring"],
            ["Projekteringsgranskning", "4.5.1, 4.5.3, 4.5.4", "Varför, vad som kontrolleras, hur brister dokumenteras"],
        ],
        [CW * 0.30, CW * 0.28, CW * 0.42],
        size=8,
    )
    y += 6
    y = h2(p, y, "09.35–10.20 | Gruppövning: Kan projekteringen starta?")
    y = wrap_insert(
        p,
        y,
        "Grupper om 3–4. En uppgift i taget. Använd projektbeskrivning, ritningar, regelverk och anteckningar.",
        size=9,
    )
    y += 2
    y = h3(p, y, "Det gemensamma kursprojektet")
    y = wrap_insert(
        p,
        y,
        "Ett fastighetsbolag planerar en ny lager- och kontorsbyggnad på cirka 12 000 m². Samma förenklade projekt används under hela kursen.",
        size=9,
    )
    for b in [
        "Lagerdel + sammanbyggd kontorsdel",
        "Kontor två våningar med personal- och teknikutrymmen; undertak + dolt utrymme ovanför",
        "Lager: öppet tak; Lokal A och Lokal B (gods m.m. i lektion 3)",
        "Lastzon kan vara ouppvärmd; det ska finnas kylrum",
        "Beställaren har skickat planritningar och vill att sprinklerritningar påbörjas direkt",
        "Inga andra handlingar har lämnats tillsammans med planritningarna",
    ]:
        y = bullet(p, y, b, size=9)
    y += 2
    y = wrap_insert(
        p,
        y,
        "Avgränsning: Ni ska inte fastställa lagerklass, riskklass, dimensionerande data eller färdig teknisk lösning. Ni undersöker om rätt underlag finns för att senare kunna göra dessa bedömningar.",
        size=9,
        bold=True,
    )

    # -------- PAGE 5 STEG + REDOVISNING --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h2(p, y, "Gruppövning – steg för steg")
    steps = [
        ("Steg 1 – Vad vet vi? (~5 min)", "Skriv högst fem uppgifter som faktiskt framgår av projektbeskrivningen."),
        (
            "Steg 2 – Vad saknas? (~7 min)",
            "Välj de fem viktigaste som saknas. Använd särskilt 4.3. Skriv varför varje behövs. Markera minst en brist mot 4.3 och ange åtgärd.",
        ),
        (
            "Steg 3 – Vilka frågor ska vi ställa? (~10 min)",
            "Formulera tre tydliga frågor till beställare/projektgrupp (exakt uppgift + gärna vem som bör svara).",
        ),
        (
            "Steg 4 – Påbörja / vänta? (~8 min)",
            "Två aktiviteter som kan påbörjas utan slutliga tekniska beslut. Två beslut som måste vänta.",
        ),
        (
            "Steg 5 – Antagande? (~5 min)",
            "Ett möjligt antagande: hur dokumenteras det, vem kontrollerar, vilken fråga skickas?",
        ),
    ]
    for t, b in steps:
        y = wrap_insert(p, y, t, size=9.5, bold=True)
        y = wrap_insert(p, y, b, size=9)
        y += 2
    y = h3(p, y, "Krav på gruppens arbete")
    for b in [
        "Alla kan förklara hur ni tänkt",
        "Korta, konkreta svar",
        "Om ni inte kan avgöra: skriv vad som saknas och till vem frågan lyfts",
    ]:
        y = bullet(p, y, b, size=9)
    y += 2
    y = h3(p, y, "Exempel på tydlighet")
    y = table(
        p,
        y,
        ["Otydlig fråga", "Tydligare fråga"],
        [
            [
                "Hur är det med vattnet?",
                "Finns ett aktuellt kapacitetsprov som redovisar tillgängligt tryck och flöde för sprinkleranslutningen?",
            ]
        ],
        [CW * 0.28, CW * 0.72],
        size=8.5,
    )
    y += 4
    y = h2(p, y, "10.20–11.05 | Redovisning och gemensam projektsammanställning")
    y = wrap_insert(
        p,
        y,
        "Alla grupper förbereder alla delar men får en huvudfråga att redovisa (≤3 min). Svar skrivs in i klassens gemensamma sammanställning.",
        size=9,
    )
    y += 2
    y = table(
        p,
        y,
        ["Del", "Vad vi gör"],
        [
            ["1. Korta gruppredovisningar", "Huvudfråga ≤3 min; övriga kompletterar kort"],
            ["2. Gemensam sammanställning", "Klassens slutsats under rätt rubrik"],
            ["3. Gemensam slutsats", "Besvara huvudfrågan; markera uppföljningsfrågor"],
        ],
        [CW * 0.38, CW * 0.62],
        size=8.5,
    )
    y += 2
    y = table(
        p,
        y,
        ["Redovisningsområde", "Det gruppen ska förklara"],
        [
            ["Vad är känt?", "Vilka uppgifter är fakta och var finns de?"],
            ["Vad saknas?", "Vilka är viktigast och varför behövs de?"],
            ["Vilka frågor ska ställas?", "Hur formuleras de tydligt och vem bör svara?"],
            ["Vad kan påbörjas?", "Arbete utan att tekniska beslut tas för tidigt"],
            ["Vad måste vänta?", "Beslut som saknar underlag"],
            ["Antaganden och risker", "Vad upptäckts och hur kontrolleras det?"],
        ],
        [CW * 0.32, CW * 0.68],
        size=8.5,
    )
    y += 2
    y = wrap_insert(
        p,
        y,
        "Avslutande huvudfråga: Har vi tillräckligt underlag för att börja rita ett färdigt sprinklersystem – eller endast för att granska, ställa frågor och förbereda nästa steg?",
        size=9,
        bold=True,
    )

    # -------- PAGE 6 ELEVLEVERANS --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h2(p, y, "11.10–11.40 | Elevleverans")
    y = wrap_insert(
        p,
        y,
        "Fyll i två och två eller i samma grupp. Använd klassens gemensamma sammanställning. Korta svar.",
        size=9.5,
    )
    y += 4
    y = h3(p, y, "A. Enkel projektsammanställning — Lektion 1")
    y = wrap_insert(p, y, "Projekt: Ny lager- och kontorsbyggnad, cirka 12 000 m²", size=9, bold=True)
    y += 4
    y = wrap_insert(p, y, "Tre saker vi vet", size=9.5, bold=True)
    for i in range(1, 4):
        y = answer_line(p, y, f"{i}.")
    y += 2
    y = wrap_insert(p, y, "Tre saker som saknas", size=9.5, bold=True)
    for i in range(1, 4):
        y = answer_line(p, y, f"{i}.")
    y += 2
    y = wrap_insert(p, y, "Tre frågor som ska ställas", size=9.5, bold=True)
    for i in range(1, 4):
        y = answer_line(p, y, f"{i}.")
    y += 2
    y = answer_line(p, y, "En sak som kan påbörjas")
    y = answer_line(p, y, "Ett beslut som måste vänta")
    y = answer_line(p, y, "Ett antagande")
    y = answer_line(p, y, "Så ska antagandet kontrolleras")
    y += 6
    y = h3(p, y, "Gruppens slutsats")
    for c in [
        "[ ] Vi har tillräckligt underlag för fullständig projektering och nödvändiga tekniska beslut.",
        "[ ] Vi kan granska och förbereda, men flera tekniska beslut måste vänta.",
        "[ ] Projektet kan inte påbörjas alls.",
    ]:
        y = wrap_insert(p, y, c, size=9.5)
        y += 2
    y += 6
    y = h3(p, y, "B. Kort projekterings-PM (½–1 sida)")
    y = wrap_insert(p, y, "Rubrik: Startläge sprinklerprojektering — Lektion 1", size=9, bold=True)
    for i, t in enumerate(
        [
            "Sammanfattning (3–5 meningar) — svar på huvudfrågan",
            "Känt underlag",
            "Saknat underlag / brister (gärna kopplat till 4.3)",
            "Öppna frågor till beställare/kravställare",
            "Antaganden och hur de verifieras",
            "Rekommenderat nästa steg inför lektion 2 (omfattning / kap 5)",
        ],
        1,
    ):
        y = wrap_insert(p, y, f"{i}. {t}", size=9)
    y += 4
    y = wrap_insert(
        p,
        y,
        "Spara leveransen — den blir startunderlag för lektion 2–7 (formativ, inte examination).",
        size=9,
        bold=True,
    )

    # -------- PAGE 7 EXIT + VIKTIGASTE --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h2(p, y, "11.40–12.00 | Summering och exit ticket")
    y = wrap_insert(
        p,
        y,
        "Jämför slutsatser, besvara huvudfrågan, sammanfatta vad en projektör kan göra när underlaget är ofullständigt.",
        size=9.5,
    )
    y += 4
    y = h3(p, y, "Exit ticket (individuell, 1–2 meningar)")
    y = wrap_insert(
        p,
        y,
        "Fråga: Vad är det viktigaste du tar med dig från dagens lektion innan ett sprinklerprojekt kan börja?",
        size=9.5,
        bold=True,
    )
    y += 4
    for _ in range(4):
        page_line_y = y + 14
        p.draw_line((ML, page_line_y), (W - MR, page_line_y), color=(0.55, 0.55, 0.55), width=0.6)
        y += 20
    y += 6
    y = h2(p, y, "12.00–12.30 | Handledningstid")
    for b in [
        "ställa frågor om projektcaset",
        "få hjälp att hitta i regelverket",
        "diskutera känt / saknas / antagande / fråga / beslut",
        "förbättra gruppens tekniska frågor",
        "färdigställa sammanställning, PM och exit ticket",
    ]:
        y = bullet(p, y, b, size=9.5)
    y += 6
    y = h2(p, y, "Det viktigaste att ta med sig")
    for b in [
        "Sprinklerprojektering börjar med kravbild, underlag och förutsättningar — inte sprinklerplacering.",
        "Planritningar visar geometri men inte hela kravbilden.",
        "SBF 120:9 och SS-EN 12845 ska användas tillsammans.",
        "Kravställare kontaktas tidigt och fastställer riskklassificering enligt SBF-texten i 4.2.",
        "Saknade uppgifter och antaganden ska dokumenteras och följas upp.",
        "När en fråga ligger utanför din nivå: beskriv osäkerheten och lyft den vidare.",
        "Behörighet, certifiering och oberoende projekteringsgranskning är del av kvalitetssäkringen.",
        "Eleven godkänner inte avvikelser — det gör kravställaren.",
    ]:
        y = bullet(p, y, b, size=9)
    y += 4
    y = h3(p, y, "Efter lektionen")
    y = wrap_insert(
        p,
        y,
        "Spara gruppens projektsammanställning + PM. Nästa: Lektion 2 — sprinklerskyddets omfattning (kapitel 5).",
        size=9.5,
    )
    y = wrap_insert(p, y, "Lektionens arbetsprincip: Läs – hitta – diskutera – tillämpa – dokumentera.", size=9.5, bold=True)
    y += 4
    y = wrap_insert(p, y, "En fråga jag tar med mig till lektion 2", size=9.5, bold=True)
    for _ in range(3):
        page_line_y = y + 14
        p.draw_line((ML, page_line_y), (W - MR, page_line_y), color=(0.55, 0.55, 0.55), width=0.6)
        y += 18
    y += 6
    y = h3(p, y, "Lektionen behandlar följande lärandemål (kursbeskrivning)")
    for b in [
        "1. Förstå hur teoretiska och praktiska aspekter samverkar genom hela projekteringskedjan – från riskanalys till färdig lösning.",
        "4. Känna till krav och praxis för certifiering, kvalitetssäkring och dokumentation i avancerade projekt.",
        "8. Granska projekt utifrån regelverk och certifieringskrav, identifiera avvikelser och vidta åtgärder för att säkerställa efterlevnad.",
    ]:
        y = wrap_insert(p, y, b, size=8.5)

    # -------- PAGE 8 TEACHER + SOURCES --------
    p = new_page(doc)
    pages.append(p)
    y = y_start()
    y = h2(p, y, "Bilaga A — Lärarhandledning")
    y = h3(p, y, "Förberedelse")
    for b in [
        "Regelverk (SBF 120:9 + SS-EN 12845) på skärm",
        "Planritningar/case 12 000 m²",
        "Quiz (denna PDF s.3 eller Kahoot)",
        "Tavla för gemensam projektsammanställning",
    ]:
        y = bullet(p, y, b, size=9)
    y += 2
    y = h3(p, y, "Vanliga feltolkningar")
    y = table(
        p,
        y,
        ["Elevtanke", "Korrekt riktning"],
        [
            ["“Vi ska rita sprinkler idag”", "Nej — startläge och underlag"],
            ["“Planritning räcker”", "Nej — se särskilt 4.3"],
            ["“Vi antar och kör”", "Antaganden dokumenteras och verifieras"],
            ["“Vi godkänner avvikelse”", "Endast kravställare"],
        ],
        [CW * 0.42, CW * 0.58],
        size=8.5,
    )
    y += 2
    y = wrap_insert(
        p,
        y,
        "Bedömning: Formativ feedback på elevleverans. Ingen examinationsbedömning av L1-leverans (kursbeskrivning).",
        size=9,
        bold=True,
    )
    y += 6
    y = h2(p, y, "Bilaga B — Källförteckning")
    y = wrap_insert(
        p,
        y,
        "Primära normer: (1) SBF 120:9 Sprinklersystem (2) SS-EN 12845:2015+A1:2020.",
        size=9.5,
        bold=True,
    )
    y = wrap_insert(
        p,
        y,
        "I lektionen särskilt: orientering; kap 1; kap 3 (bl.a. 3.13); kap 4 (4.1–4.3, 4.4.5, 4.5.1/3/4).",
        size=9,
    )
    y = wrap_insert(
        p,
        y,
        "Kursinterna: Kursbeskrivning Sprinklerprojektering 3; originallektion sources/lektion-01-original.pdf.",
        size=9,
    )
    y = wrap_insert(
        p,
        y,
        "Får inte användas som primär norm: NFPA 13; SBN 2002:19 som ersättning för SBF 120:9 / EN 12845.",
        size=9,
        bold=True,
    )
    y += 6
    y = h3(p, y, "Koppling till kursmål (ur kursbeskrivning)")
    y = table(
        p,
        y,
        ["Denna lektion", "Kursmål"],
        [
            ["Hitta i SBF/EN", "Använda SBF 120:9 + SS-EN 12845; hitta krav/tabeller/bilagor"],
            ["Känt/saknat/antagande/fråga", "Skilja känd information, antaganden och saknade uppgifter"],
            ["Elevleverans", "Formativt underlag till L2–7 (inte examination)"],
        ],
        [CW * 0.36, CW * 0.64],
        size=8.5,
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
    sys.exit(0)
