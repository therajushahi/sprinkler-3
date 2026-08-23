# Epic: Lektion 1 — färdig, kvalitetssäker lektion

## Goal Spec

En **färdig, genomgången och kvalitetssäker version av Lektion 1** i kursen *Sprinklerprojektering 3* — en lektion som eleverna faktiskt kan gå på och som ger dem en stabil grund för resten av kursen.

### Kärnbehov
En färdig, pedagogisk lektionsplanering med **allt material** som behövs för första lektionstillfället.

### Konkret
1. Lektionen ska vara **tydlig, nybörjaranpassad och sammanhängande**.
2. Eleverna ska förstå:
   - vad projektering av sprinkler innebär
   - hur de använder **SBF 120:9** och **SS-EN 12845**
   - hur de hanterar osäker information
3. De ska kunna skilja på: **känt**, **saknat**, **antagande** och **fråga**.
4. Lektionen ska passa inom **08:30–12:30** med rätt pauser och handledning.
5. Den ska följa kursens gemensamma struktur (**Läs – hitta – diskutera – tillämpa – dokumentera**) och leda fram till en **elevleverans** (frågelista + enkelt projekterings-PM) som kan användas i lektion 2–7.

## Acceptance Criteria (definition of done)

### A. Pedagogik & struktur
- [ ] Schema 08:30–12:30 med start, quiz/genomgång, hitta i regelverket, gruppövning, redovisning, elevleverans, summering/exit ticket, handledning och rimliga pauser
- [ ] Huvudfråga tydlig: *Kan vi starta sprinklerprojekteringen med det underlag vi har?*
- [ ] Arbetsform Läs–hitta–diskutera–tillämpa–dokumentera genomgående
- [ ] Nybörjaranpassat språk (svenska), sammanhängande flöde

### B. Lärandemål
- [ ] Mätbara lärandemål som speglar: kravbild/underlag, känt/saknat/antagande/fråga (beslut), hitta i kap 1/3/4, formulera frågor till beställare, dokumentera startläge, grund om projekteringsansvar och granskning
- [ ] Mappning mot kursbeskrivningens mål för lektion 1–7

### C. Regelverk
- [ ] Endast SBF 120:9 + SS-EN 12845 som primära källor
- [ ] Tydliga hänvisningar till kap 1, 3, 4 (inkl. 4.1–4.3, 4.4.5, 4.5 där relevant)
- [ ] Inga felaktiga primärkällor (NFPA 13 / SBN 2002:19 som norm)

### D. Materialpaket (första tillfället)
- [ ] Lärarhandledning / lektionsplan
- [ ] Elevmaterial (innehåll + förberedelseläsning)
- [ ] Quiz eller motsvarande repeterande moment
- [ ] Gruppövning kopplad till kursprojektet
- [ ] Mall för elevleverans: frågelista + enkelt projekterings-PM
- [ ] Exit ticket / summering
- [ ] Källförteckning

### E. Kontinuitet
- [ ] Elevleverans uttryckligen användbar som underlag i lektion 2–7
- [ ] Gap-analys mot befintlig `sources/lektion-01-original.txt` (behåll / ändra / lägg till)

### F. implementation_ready
- [ ] `implementation_ready=true` **endast** när slices levererar filer under `content/lektion-1/` som uppfyller A–E, med mätbara gates per slice
- [ ] Annars `implementation_ready=false` med explicita gaps

## Källor & final outcome
- `sources/lektion-01-original.pdf` — befintlig lektion (visuell/strukturell referens för slutprodukt)
- `sources/kursbeskrivning.pdf` — kurskontext L1–12, examination
- `sources/lektion-01-original.txt` / `kursbeskrivning.txt` — textutdrag för agenter
- `references/FINAL-OUTCOME.md` — definition av färdig produkt
- `references/REGELVERK.md` — tillåtna normer

## Out of scope
- Lektion 2–12 fullständigt material
- Revit/MagiCAD-modellering (lektion 8–12)
- Publicering i externt LMS
- Godkännande av avvikelser från regelverket (elev beslutar inte)
