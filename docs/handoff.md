# Handoff (independent of any chat or memory)

Portuguese mirror: [`handoff.pt-BR.md`](handoff.pt-BR.md). Written 2026-11-23. Everything needed to continue is in the repository and in this file.

## 1. What this project is

São Paulo Transit Desert Mapper (technical project) / FabiWay (app prototype). Repository: `Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper`. Base commit used for the update package: `32acacd` (branch `main`). Deadline recorded for the project: 2026-12-05.

## 2. Three things that must not be confused

| Thing | What it is | State |
|---|---|---|
| **Earlier run, reported by Claude** | `src/data/prepare_ibge.py` and the checks behind `docs/data-validation.md` were run in Claude's review environment on 2026-11-19 | Reported, **not reproduced** by the author |
| **Its report** | `reports/validation/ibge_sectors_sao_paulo_report.json` and the figures in the docs (27,301 sectors; sum 11,451,999; 412 zeros as 373/1/32/6; 3 invalid geometries) | Exists; unverified locally |
| **New version prepared (this package)** | `src/transit_deserts/`, `config/`, `tests/`, `app/`, `notebooks/`, `presentation/`, `report/`, docs | Written and statically checked only; **nothing executed** |

Exact record: **Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária.**

## 3. Approved decisions (do not reopen without an explicit request)

Whole municipality (urban and rural); population analysis is the main result, territorial coverage the comparison; `v0001` = "Total de pessoas"; missing is not zero; zeros preserved without imputation and labelled "população registrada igual a zero"; ranking eligibility `v0001 > 0` with no additional cutoff; two separate rankings, no combined score or weights.

## 4. Pending (no value fixed anywhere in the code)

Distance threshold (candidates 400/500/800/1,000 m) and inclusive/exclusive boundary; walking speed (candidates 3.6/4.8/5.4 km/h); GTFS service window; role of frequency; radial distance as ranking basis; uniform-distribution hypothesis; tie-breakers; treatment of 3 invalid geometries (**repair suspended**: authorised once for a derived copy, postponed, not executed; needs specific new authorisation). Without an approved speed: "Conversão em minutos não realizada: velocidade de caminhada pendente de aprovação."

## 5. How the code protects the decisions

`config/parameters.yaml`: a parameter is usable only with `status: approved`, a non-null `value` and `approved_on`. Anything else raises a block that stops only the dependent step (exit code 2). Exploratory scenarios live in `config/scenarios_exploratory.yaml` and are labelled `exploratory_not_approved`; they never change the main config. Tests exist for each rule (written, not run).

## 6. What was and was not done (2026-11-23)

Done: files written in an isolated environment; `ruff` (F, E9) on `src`, `tests`; syntax parsing of Python, JSON, YAML; JavaScript syntax check (`node --check`) of the presentation script and the map template script; PDF rendering of the report from static HTML; one-off import of `app/i18n.py` (data-only file) to compare English and Portuguese keys.
Not done: dependency installation, `pytest` (collect or run), pipeline, notebooks, app, `prepare_ibge.py`, opening any HTML in a browser, GitHub Actions, commit, push, Release, deployment, geometry repair, changes to settings, project instructions or persistent memory.

## 7. Presentation and speaker notes

`presentation/index.html`: 15 slides (CRISP-DM order; the 7 professor questions on slide 2), English default, Portuguese on `L`. The 💡 Insight panel (`P` or `N`) holds the full spoken text of each slide and appears **in the same window**, so they are visible if you share it. A mechanism for private notes during projection is **not implemented or tested**; use the printed script `presentation/oral-script.pt-BR.md` (or `.md` for English). No audio, no music, no external service. A slide PDF was **not** produced (it needs a browser): in the browser use the PDF button (print, "Save as PDF"). The report PDFs in `report/` were made from static HTML.

## 8. First practical action

Follow `docs/mac-guide.md`, steps 1 to 8 (minimum path), and fill the Part F table. Then decide the pending parameters one by one.

## 9. Pending items outside the parameters

Portuguese mirrors written 2026-11-24 (`docs/data-validation.pt-BR.md`, `assets/dataset-sources-and-downloads.pt-BR.md`, `data/raw/IBGE/README.pt-BR.md`). IBGE primary total with version and date; GTFS date and completeness; licences of GeoSampa and ARTESP; the tool called "Laya" (link needed); confirmation of unverified professor requirements; status of PL 2338/2023 in the Câmara; opening and testing every HTML file in a browser.

## 10. Do not push or commit

`.venv/`, `data/raw/IBGE/*.tar.gz` and `.gpkg`, `data/processed/`, `.pytest_cache/`, `__pycache__/`, any `.env`. The new `.gitignore` already excludes them. Do not delete the old `.github/workflow/` or the root `devcontainer.json` without reviewing `docs/migration-and-removals.md`.
