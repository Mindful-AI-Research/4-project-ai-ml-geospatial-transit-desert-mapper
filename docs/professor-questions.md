# Guiding questions from the professor: how the project answers them

Portuguese mirror: [`professor-questions.pt-BR.md`](professor-questions.pt-BR.md). Written 2026-11-24 from the professor's message of that day.

**What the project does.** It shows, for each census sector of the municipality of São Paulo, how far it is from bus stops with scheduled service and how many people live there. **The problem it addresses:** low access to scheduled public transport is usually described with one distance sentence ("the stop is 500 m away"). That hides how many people are affected and what the map leaves out (slopes, sidewalks, crossings).

**How the questions fit.** The approved scope is the whole municipality (main analysis). The professor's questions are about "a neighborhood", so they are answered as a **case study inside the municipal analysis**, in a *territory sheet*. The scope decision is not reopened.

## Status labels used everywhere (slides, HTML, README)

| Label | Meaning |
|---|---|
| **Verified** | Checked against the project's own data or code, with the place stated |
| **Estimate (scenario)** | Computed under a parameter that is a *proposal*, not yet approved; never a result |
| **External research, to confirm** | Found on the web; source and date given; not yet confirmed with the primary body |
| **Pending** | Not done; the missing input is named |

## Case-study areas (proposal, not yet confirmed)

| Role | Area | Why proposed | To check on the data |
|---|---|---|---|
| Main | **Grajaú** | Peripheral; a CPTM Line 9-Esmeralda station exists (so questions 3 and 5 apply) | Population, number of scheduled stops, `NM_BAIRRO` / `NM_DIST` match |
| Contrast | **Parelheiros** | Peripheral; no rail station (a Line 9 extension is only under study, see question 6); fits the feeder-bus example of question 7 | Same |

The final choice must come from written criteria checked on the data (population, scarcity of scheduled stops, rail presence, data availability). **No criterion has an approved threshold.** The author confirms the areas.

## The seven questions

| # | Question | Answer now | Status | What is missing |
|---|---|---|---|---|
| 1 | Why was the neighborhood chosen? | Proposed criteria and areas above | **Pending** (author's confirmation) | Criteria computed on the data; the author's decision |
| 2 | Population of the neighborhood | Defined as the sum of `v0001` ("Total de pessoas") over the sectors inside the area. Municipal total for context: 11,451,999 (earlier run reported by Claude, not reproduced on the author's Mac) | **Pending** | The sector layer has the columns `NM_BAIRRO` and `NM_DIST` (listed in the 2026-11-19 inspection record in `assets/dataset-sources-and-downloads.md`), so a link may exist. **Desconhecido nos materiais fornecidos:** whether they are filled for every sector of the area, and whether Grajaú and Parelheiros appear as `NM_BAIRRO` or only as `NM_DIST` values (to my knowledge both are municipal districts: to confirm in the data). Why it matters: the unit of the sum (bairro or distrito) changes the population. Do not assume: that the IBGE neighborhood equals the City Hall district boundary. Evidence needed: the distinct values of `NM_BAIRRO` and `NM_DIST` in the prepared layer |
| 3 | When did metro/train arrive? | **Grajaú:** the current station on Line 9-Esmeralda was rebuilt and reopened on 21 April 2008; an earlier FEPASA station existed (opening year given as 1992 and as 26 Sep 1996 in the same source) and was deactivated in December 2001. **Parelheiros:** no rail station found | **External research, to confirm** | Confirmation with CPTM or Metrô. Source: [Wikipedia, Grajaú (CPTM)](https://en.wikipedia.org/wiki/Graja%C3%BA_(CPTM)), a secondary source that contradicts itself on the first opening year |
| 4 | Tools and libraries | Python 3.12; pandas, numpy, geopandas, pyogrio, shapely (≥ 2), scipy, pyyaml; MapLibre GL JS 5.6.0 (offline interactive map, BSD-3-Clause, vendored); pytest and ruff; GitHub Actions; JupyterLab for notebooks | **Verified** (from `requirements*.txt`, `vendor/`, `.github/workflows/`) | The code is written but not yet run end to end |
| 5 | Time from the farthest point to Sé, Pinheiros and Barra Funda | **Not answered as asked.** The method measures straight-line distance to the nearest stop, not a trip. An *exploratory benchmark* can give straight-line distance from the farthest sector point to the nearest stop and to the three stations; minutes only as distance ÷ speed under a proposed speed (4.8 km/h, with 3.6 and 5.4 as sensitivity) | **Pending** (speed not approved) | The author's approval of the speed; a definition of "farthest point"; station coordinates (GeoSampa layer, date and licence pending). A real trip time needs transit routing over the GTFS, which is not implemented |
| 6 | Any forecast of improvement? | **Parelheiros:** on 13 Apr 2026 the state governor said the concessionaire was finishing studies to extend Line 9-Esmeralda from Varginha toward Parelheiros. The report gives no approval, date or cost, and no certainty about a bus link ([Diário do Transporte](https://diariodotransporte.com.br/2026/04/13/motiva-esta-concluindo-os-estudos-para-levar-a-linha-9-esmeralda-para-parelheiros-diz-tarcisio/)). **Grajaú:** not researched yet | **External research, to confirm** (Parelheiros); **Pending** (Grajaú) | Primary documents (CPTM, state and city plans) |
| 7 | Proposed solution | Two **hypotheses**, not results: (a) extend a rail line that already reaches a nearby neighborhood; (b) a bus or micro-bus line from the area to the nearest rail station. The method could test them by recomputing results A and B with hypothetical stops | **Pending**: hypotheses only, effect unknown | The hypothetical-stops scenario is **not implemented** in the package; it needs the author's authorization and approved parameters |

## What may and may not be said

- **May say:** which questions the project answers, which are pending, and why.
- **Must not say:** that any area is "the worst", that a proposal would work, or that the benchmark is a real trip time.
- Sources from the web are research leads. Confirm them with the primary body before they go into the final report.

> Analytical result based on open data and on parameters approved by the author. It does not measure service quality and does not replace field assessment.
