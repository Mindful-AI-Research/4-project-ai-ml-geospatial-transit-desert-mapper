# CRISP-DM mapping

Portuguese mirror: [`crisp-dm.pt-BR.md`](crisp-dm.pt-BR.md). Where each CRISP-DM phase stands. "Done" means the artefact exists, not that it was validated.

| Phase | What exists | State | Open |
|---|---|---|---|
| 1. Business understanding | Briefing summary (PDF), methodology, product note | Done for the first version | Confirm unverified requirements with the professor |
| 2. Data understanding | IBGE audit, GTFS audit, GeoSampa inspection, `docs/data-validation.md` | Done in Claude's review environment; **not reproduced on the Mac** | IBGE primary total; GTFS date and completeness; GeoSampa licence |
| 3. Data preparation | `src/data/prepare_ibge.py`; validation and GTFS code in `src/transit_deserts/` | Script run in review environment; package **not executed** | Geometry repair suspended; service window pending |
| 4. Modelling | Rule-based metrics (A, B) and two rankings. No machine-learning model | Code written, not executed | Threshold, boundary rule, hypothesis, tie-breakers pending |
| 5. Evaluation | Synthetic tests (written), real-data checks (written, skip if absent), exploratory sensitivity | **Not executed** | Run on the Mac, review by hand; validation of the indicators themselves has not started |
| 6. Deployment | FabiWay viewer (separate repository), offline map, HTML presentation, CI workflow | Written; not opened in a browser by the package author | Nothing is published |

Note: the earlier README promised a "spatial-CV model benchmark". This package contains no such model; if the course requires one, it is a separate, still-undefined work item (see `docs/governance.md`, section 2).
