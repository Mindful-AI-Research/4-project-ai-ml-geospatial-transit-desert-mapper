---
title: "São Paulo Transit Desert Mapper (FabiWay): technical report"
subtitle: "Status as of 2026-11-24. Portuguese version: report.pt-BR.md"
---

**Author:** Fabiana Campanari · **Professor:** Giovani Giulio Tristão Thibes Vieira · PUC-SP, FACEI, BSc in Human-Centered AI & Data Science, 2026.

> Analytical result based on open data and on parameters approved by the author. It does not measure service quality and does not replace field assessment.

## 1. Summary

The project studies how far each census sector of the whole municipality of São Paulo is from bus service scheduled in the SPTrans GTFS, and how many people live there. The package delivered with this report contains a documented method, a Python implementation, written tests, a read-only app prototype, an offline map generator and a presentation. **It contains no final results**: no ranking has been computed, because the method parameters that the author has not approved are deliberately left `pending`, and the code refuses to guess them.

## 2. Questions the project answers

The professor's seven guiding questions are answered as a **case study inside the municipal analysis** (proposed areas: Grajaú, main; Parelheiros, contrast; the author confirms them). Detail and sources: `docs/professor-questions.md`.

| # | Question | Where it stands | Status |
|---|---|---|---|
| 1 | Why the neighborhood? | Criteria proposed; no approved threshold | Pending |
| 2 | Population | Sum of `v0001` over its sectors; layer has `NM_BAIRRO`/`NM_DIST`; match with the chosen areas unknown in the materials provided | Pending |
| 3 | Rail arrival | Grajaú: Line 9-Esmeralda station rebuilt and reopened 21 Apr 2008; Parelheiros: none found | External research, to confirm |
| 4 | Tools | Python 3.12, pandas, geopandas, pyogrio, shapely, scipy, pyyaml, MapLibre GL JS, pytest, ruff | Verified (not yet run end to end) |
| 5 | Time to Sé, Pinheiros, Barra Funda | Not answered as asked: straight-line distance, not a trip; minutes need an approved walking speed | Pending |
| 6 | Forecast | Parelheiros: Line 9 extension under study (13 Apr 2026), no approval, date or cost; Grajaú not researched | External research, to confirm |
| 7 | Proposed solution | Two hypotheses (rail extension; feeder bus line); effect unknown; test not implemented | Pending |

## 3. Problem and users

A statement such as "the stop is 500 m away" says little about the street: slopes, missing sidewalks and crossings are not in the data. The project makes the distance-and-people question explicit while being honest about what it leaves out. Intended readers (fictional personas so far): students and researchers, community groups, reviewers. Whether real users want this is unknown in the materials provided.

## 4. Data

| Source | Use | Open point |
|---|---|---|
| IBGE Census 2022, census sectors | `v0001` ("Total de pessoas") and geometry, EPSG:31983 after preparation | Primary total, version and reference date to confirm |
| SPTrans GTFS | Stops and scheduled departures (frequency-based feed) | Feed date and completeness unknown |
| GeoSampa | Context layers | Date and licence pending |

The Census and the transport feed have different reference dates. Data are aggregated by sector; no personal data is processed.

## 5. Method

1. Sectors and stops are placed in a metric CRS (EPSG:31983).
2. **Result A** (binary): the sector's representative point is within the approved distance of an eligible stop. A stop is eligible if it has enough scheduled departures in the approved service window; each GTFS run is counted once.
3. **Result B** (territorial): fraction of the sector area inside the union of stop buffers, so overlaps are not double counted. Invalid geometries get no value and are not repaired.
4. **Two separate rankings**, with no combined score or weights: worst accessibility (largest distance), and most estimated people affected (`v0001 × (1 − B)`, only under an approved uniform-distribution hypothesis; an aggregate estimate, never an exact count).

Population is `v0001 > 0` for ranking eligibility, with no additional cutoff. Zeros are kept without imputation ("população registrada igual a zero"); missing is not zero. No minutes are computed: *Conversão em minutos não realizada: velocidade de caminhada pendente de aprovação.*

## 6. Decisions

| Approved by the author | Pending (no value fixed in code) |
|---|---|
| Whole municipality; population first, coverage as comparison | Distance threshold (candidates for comparison: 400, 500, 800, 1,000 m) and inclusive/exclusive boundary |
| `v0001` = "Total de pessoas"; zeros preserved | Walking speed (candidates 3.6, 4.8, 5.4 km/h) |
| Eligibility `v0001 > 0`; two separate rankings | Service window, role of frequency, radial distance as basis |
| | Uniform-distribution hypothesis; tie-breakers; the 3 invalid geometries (repair suspended) |

## 7. Evidence and its limits

| Statement | Where checked | State |
|---|---|---|
| 27,301 sectors; sum of `v0001` = 11,451,999; 412 registered zeros (373/1/32/6); 3 invalid geometries (`355030842000772`, `355030857000168`, `355030858000491`) | Earlier run of `src/data/prepare_ibge.py` and checks reported by Claude in its review environment | **Not reproduced on the author's Mac** |
| Static checks of the new code (lint, syntax, file parsing) | Review environment, 2026-11-23 | Done; they do not show that anything works |
| Unit, integration and real-data tests | Written | **Not executed**; no pass or fail counts exist |
| App, map, presentation, notebooks | Written | Not run in a browser or kernel by the package author |

Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária.

## 8. Limits of interpretation

A stop is not a service; GTFS is scheduled supply. A straight line is not a walking route. The representative point is not where everyone lives. People estimates rest on an assumption. For neighborhoods, use "low access". The Census and the feeds have different dates.

## 9. Governance and privacy

The pipeline is rule-based; there is no trained model. Every run records input hashes, parameter status and package versions; outputs are never overwritten silently; a person reviews any figure before publication. LGPD (Lei 13.709/2018) and the EU AI Act (Regulation (EU) 2024/1689) are read as references for good practice; the AI-Act timeline was still moving as of the consulted sources, and the status of Brazil's PL 2338/2023 in the Câmara was not verified. **No legal-compliance or market-validation claim is made.**

## 10. Next steps

1. Run preparation and tests on the Mac (`docs/mac-guide.md`) and record the outcome.
2. Decide each pending parameter with a written reason.
3. Run the pipeline and review each output by hand.
4. Confirm the unverified requirements with the professor.
5. Show the result to a few real readers before claiming usefulness.

## Sources

Repository documents: `docs/methodology_proposal_pt.md`, `docs/data-validation.md`, `docs/governance.md`, `assets/dataset-sources-and-downloads.md`. External: [Lei 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm); [European Parliament, June 2026](https://www.europarl.europa.eu/news/en/press-room/20260611IPR45207/ai-act-ep-approves-simplification-measures-and-nudifier-app-ban); [Senado, PL 2338/2023](https://www25.senado.leg.br/web/atividade/materias/-/materia/157233).
