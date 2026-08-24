# Workflow gates — Education delivery (binding for agents)

## Design contract
Deliver a **classroom handout PDF** with visual/structure parity to `sources/lektion-01-original.pdf`.

Dense **7–9 pages**, timed sections, real tables, fill-in forms.  
**Reject** markdown-dump PDFs, blank quiz, pipe-text tables, `.md` filenames on pages.

### Required page flow
1. Title + meta bar + huvudfråga + objectives + prep table  
2. Schema + concepts (känt/saknas/antagande/fråga/beslut)  
3. **Full quiz** (8–12 questions + answer lines + facit) — never blank  
4. Hitta i regelverket table + 12 000 m² case  
5. Steps 1–5 + redovisning  
6. Elevleverans forms + short PM  
7. Exit ticket + takeaways + L2 bridge  
8. Optional: lärarhandledning + källförteckning  

Norms: **SBF 120:9 + SS-EN 12845 only**.

## Reviewer SOURCE GATE (hard block)

Reviewer MUST open and compare **both**:
1. `sources/lektion-01-original.pdf`  
2. Delivered PDF + `content/lektion-1/*`

| Gate | Block if |
| --- | --- |
| G1 Sources read | No comparison to original PDF |
| G2 Structure | Missing timed flow / huvudfråga / concepts / case / steps / elevleverans / exit |
| G3 Quiz | Missing, blank, or no questions+lines+facit |
| G4 Design | Markdown dump; no real tables/forms |
| G5 Parity | Materially worse than original without documented reason |
| G6 Norms | NFPA 13 / SBN 2002:19 as primary |
| G7 Language | Not coherent Swedish classroom |
| G8 Traceability | No behåll/ändra/lägg till vs original |

**Approve only if G1–G8 pass** and you would hand the PDF to students.

Reviewer must output: G1–G8 checklist, `sources_compared`, `decision: approve|block`.
