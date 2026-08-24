# EPIC: Förfina och kvalitetssäkra lektion 1 – Projektstart och projekteringsförutsättningar

**Iteration:** 2 (course-owner epic)  
**Repo:** therajushahi/sprinkler-3 · base `main`  
**Midfleet:** `midfleet-zqg` · Project SPRINKLER-3  
**GitHub:** #1  

## Mål

Förfina den **befintliga** lektion 1 i kursen Sprinklerprojektering 3 så att den ger en tydlig, nybörjaranpassad och sammanhängande start på kursen.

Eleverna ska introduceras till kursprojektet och lära sig att använda sprinklerregelverket som ett arbetsverktyg. De ska kunna skilja mellan kända projektförutsättningar, saknade uppgifter, antaganden och frågor som behöver lyftas till ansvarig projektör eller kravställare.

**Endast nödvändiga ändringar.** Befintligt innehåll som fungerar ska behållas.  
**Originalfilen får inte skrivas över** innan reviderad version granskats och godkänts av kursansvarig.

## Huvudfråga (canonical)

> Vilka uppgifter behöver vi ha innan projekteringen kan börja, och hur dokumenterar vi det som är känt, saknas eller behöver kontrolleras?

## Bakgrund

Sprinklerprojektering 3 = regelverksdel + senare praktisk del. Lektion 1 lägger grunden men behandlar **inte** senare lektioner i detalj.

Arbetsgång: **Läs – hitta – diskutera – tillämpa – dokumentera.**

Målet är **inte** utantillkunskap. Eleverna ska förstå uppbyggnad, följa hänvisningar och se vilka uppgifter som behövs för ett projekteringsbeslut.

## Källor (obligatoriska)

Arbetet ska grundas på:

- SBF 120:9  
- SS-EN 12845:2015+A1:2020  
- befintlig lektion 1 (`sources/lektion-01-original.pdf`)  
- kursbeskrivningen (`sources/kursbeskrivning.pdf`)  
- kursschemat  
- kursplanens **nio lärandemål** (formulering **exakt** från kursplanen — får inte skrivas om)  
- underlagen för det gemensamma lager- och kontorsprojektet  
- kursens fastställda instruktioner och avgränsningar  
- `references/WORKFLOW-GATES.md`, `references/REGELVERK.md`

Uppgifter får **inte** hämtas från minnet om de kan kontrolleras i källorna. Saknas/otydligt/motsägelsefullt → dokumentera som **blockerande fråga**.

## Omfattning (grundläggande nivå)

- kursens syfte, upplägg och examination  
- det gemensamma lager- och kontorsprojektet  
- sprinklerprojektörens grundläggande arbetsgång  
- skillnad krav / projektförutsättning / projekteringsbeslut  
- hur SBF 120:9 och SS-EN 12845 används tillsammans  
- innehållsförteckning, kapitel, tabeller, bilagor, hänvisningar  
- att SBF-text kan komplettera, ändra eller lägga till krav vs standarden  
- vad som är känt i kursprojektet  
- vilka projektuppgifter som saknas  
- hur antaganden dokumenteras  
- hur tydliga frågor formuleras till projektör/kravställare  
- hur ett enkelt projekterings-PM byggs upp  

## Gemensamt kursprojekt (L1-nivå)

Övergripande: Lokal A/B, kontor/personal, teknik, undertak i delar, öppet tak i lager, kylrum och område med risk för minusgrader, sprinklercentral, vanliga samordningsfrågor.

I L1: **inte** fastställa slutliga riskklasser, systemtyper eller tekniska lösningar — identifiera vad som finns och vad som behöver utredas.

## Avgränsningar (får endast nämnas kort för progression)

- L2 sprinklerskyddets slutliga omfattning  
- L3 riskklassificering  
- L4 dimensionerande data / vattenförsörjning  
- L5 systemtyp / sektionsindelning  
- L6 sprinklerval / placering  
- L7 rörnät / hydraulik  
- detaljerade Revit/MagiCAD-moment  
- fullständiga projekteringshandlingar  
- avancerade beräkningar / specialsystem  

## Pedagogiska krav

Konkret, nybörjaranpassat. Tydligt skilja:

- känt underlag  
- saknat underlag  
- antagande  
- fråga  
- preliminär bedömning  
- fastställt projekteringsbeslut  

Inga gissningar: saknas underlag → dokumentera osäkerhet + tydlig fråga.

## Lektionstid (hård gate)

- **08.30–12.30** (exakt fyra timmar)  
- **Alla pauser = 5 minuter**  
- **Handledning sist = 30 minuter**  
- Ryms inte innehållet → **minska omfattning**, öka inte tempot  

## Lektionsstruktur (måste finnas)

titel/tema · huvudfråga · syfte och lärandemål · regelverkskoppling · förberedelse/läsanvisningar · frågor att fundera på · tydlig tidsplan · intro kurs+projekt · regelverksorientering · Hitta tillsammans · kort quiz/diskussion med facit · gruppövning · redovisning · elevleverans · summering · exit ticket · handledning  

Quiz = intro/diskussion, **inte** examination. Inte kräva tekniska tabellvärden.

## Hitta tillsammans

Träna: innehållsförteckning, kapiteluppbyggnad, enkel hänvisning, tabeller/bilagor, SBF vs EN, var projektfråga undersöks vidare. Kort — inte full regelverksgenomgång.

## Gruppövning

Sortera projektuppgifter i **fyra kategorier**:

1. Detta vet vi.  
2. Detta saknas.  
3. Detta är ett möjligt antagande.  
4. Detta måste ställas som en fråga.  

Därefter: tydliga frågor · till vem · varför behövs · dokumentera antaganden · påbörja enkelt projekterings-PM.  
**Inte** kräva riskklass/dimensionering/färdig systemlösning.

## Elevleverans

1. **Frågelista** (saknade/osäkra uppgifter)  
2. **Enkelt projekterings-PM** minst: projektnamn, övergripande omfattning, tillgängliga underlag, kända förutsättningar, saknade uppgifter, antaganden, frågor, ansvarig per fråga, datum, dokumentstatus  

Ska kunna användas i **lektion 2–7**.

## Arbetsroller → Midfleet roster

| Kursroll | Roster |
| --- | --- |
| 1 Regelverksanalytiker | analyst |
| 2 Lektionsförfattare | implementer (Grok) |
| 3 Kvalitetsgranskare | epic_reviewer + pr_verifier (Grok, sources gate) |
| 4 Kursansvarig | product_owner (+ mänsklig godkännande) |

## Godkännandekriterier

- tydlig intro till kurs + projekt  
- SBF/EN-relation korrekt och enkel  
- träning i att hitta i regelverket  
- känt/saknat/antagande/fråga tydligt  
- inga beslut som hör till senare lektioner  
- inga detaljerade Revit/avancerade beräkningar  
- lärandemål **exakt** från kursplan  
- tid 08.30–12.30, pauser 5 min, handledning 30 min sist  
- gruppövning → elevleverans  
- elevleverans användbar L2–7  
- osäkerheter som tydliga frågor  
- kursansvarig granskat/godkänt  

## Leveranser (måste finnas i PR)

1. Kort analys av befintlig lektion 1  
2. Förslag på endast nödvändiga ändringar  
3. Fullständig reviderad lektion 1  
4. Facit/vägledning quiz + gruppövning  
5. Exempel frågelista  
6. Exempel/mall projekterings-PM  
7. Kort kvalitetsgranskningsrapport  
8. Lista kvarstående frågor/osäkerheter  
9. **Ändringslogg** (vad ändrats och varför)  
10. Visuellt kontrollerad Word-version om verktyg finns; annars classroom PDF + md  

## Branch / process

- Branch: `feat/midfleet-zqg-lektion-1-iter2` från `main`  
- Utgå från `sources/lektion-01-original.pdf` — minimal diff  
- PR till `main`; PDF/Word länkade på GitHub #1  
- Skriv **inte** över original under `sources/`  
