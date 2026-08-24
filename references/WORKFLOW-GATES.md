# Workflow gates — Iteration 2 (course-owner epic)

Canonical epic: `EPIC.md` (friend/course-owner text).

## Design / content contract
- **Minimal change** to existing lesson 1; keep what works.
- **Do not overwrite** `sources/lektion-01-original.pdf` before approval.
- Main question (exact): *Vilka uppgifter behöver vi ha innan projekteringen kan börja, och hur dokumenterar vi det som är känt, saknas eller behöver kontrolleras?*
- Timebox hard: 08.30–12.30, pauses 5 min only, handledning 30 min last, sum = 4h.
- Learning objectives: **verbatim from course plan** (9 goals) — never paraphrase.
- Group exercise: four buckets — vet vi / saknas / antagande / fråga — then PM.
- Deliverables 1–10 in EPIC.md must all appear in the PR.
- Norms: SBF 120:9 + SS-EN 12845 only. No memory-sourced facts if checkable in sources.
- No L2–7 deep content, no Revit detail, no advanced calc.

## Reviewer SOURCE GATE (hard BLOCK)

Compare **both**:
1. `sources/lektion-01-original.pdf` (+ kursbeskrivning / course plan extracts as needed)
2. Delivered revised lesson (PDF/Word + package)

| Gate | Block if |
| --- | --- |
| G1 Sources | No evidence of comparison to original + listed sources |
| G2 Minimal diff | Unnecessary rewrite; working original content discarded without reason |
| G3 Main question | Wrong/missing canonical huvudfråga |
| G4 Time | Schedule ≠ 08.30–12.30 or pauses ≠ 5 min or handledning ≠ 30 min last |
| G5 Objectives | Learning goals rewritten (not exact from course plan) |
| G6 Scope creep | L2–7 detail, Revit, risk class final, hydraulics, etc. |
| G7 Pedagogy | känt/saknat/antagande/fråga/beslut blurred; encourages guessing |
| G8 Deliverables | Missing any of EPIC deliveries 1–10 (esp. ändringslogg, PM mall, frågelista, facit) |
| G9 Design | Handout quality collapses vs original without documented improvement |
| G10 Norms | Wrong primary norms or invented facts |

**Approve only if G1–G10 pass** and course owner would teach from it.

Output required: checklist G1–G10, `sources_compared`, `decision: approve|block`, blockers list.
