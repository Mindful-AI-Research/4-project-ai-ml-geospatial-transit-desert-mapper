# São Paulo Transit Desert Mapper methodology (English mirror)

Mirror of `docs/methodology_proposal_pt.md` (Portuguese original), consolidated 2026-11-20 and updated 2026-11-23. The original path is kept so that references do not break. If the two differ, the Portuguese original prevails until this mirror is updated.

Analytical notice: "Analytical index based on open data and on thresholds chosen by the group. It does not measure service quality and does not replace field assessment."

Notice for time and routes: "Walking time estimated with an assumed average speed and straight-line distance or a computed route. It does not consider sidewalks, slopes, crossings, safety, accessibility or operating hours."

## 1. Status

| Category | Items |
|---|---|
| Decisions approved by the author | (1) Direction C: population analysis is the main result and territorial coverage is the comparison. (2) Scope: the whole São Paulo municipality, urban and rural sectors, with no automatic exclusion of categories. (3) Zeros preserved, with no imputation, labelled "registered population equal to zero", outside the people-affected ranking and inside the territorial diagnosis and the audit. (4) Initial eligibility for the population rankings: `v0001` > 0, with no additional cutoff. (5) Two separate rankings, with no combined weights |
| Procedures run in Claude's review environment | Download and inspection of the IBGE file; reading of the dictionary; consistency checks; geometry-validity test; GTFS audit; run of `src/data/prepare_ibge.py` (municipality 3550308, 27,301 sectors, EPSG:31983). Details and limits in `docs/data-validation.md` |
| Changes not yet applied to the repository | All prepared files: documents, `src/data/prepare_ibge.py` (unchanged), the JSON report and the new code in `src/transit_deserts/`, `config/`, `tests/`, `app/`, `notebooks/`. The subset in `data/processed/` is not versioned: the script recreates it. Local reproduction on the Mac pending: prepare_ibge.py was not executed by the user. Tests were written, not executed |
| Proposals pending approval | "Served" threshold; walking speed; GTFS service window; radial distance as the basis; uniform-distribution hypothesis for estimating people; ranking tie-breakers; treatment of the 3 invalid geometries (repair suspended; needs specific authorization). No additional small-population cutoff will be proposed without an explicit request from the author |
| Pending data or verification | IBGE primary total (version and reference date); feed date and completeness of the GTFS; date and licence of GeoSampa; ARTESP and OSM not yet downloaded |

## 2. Origin of the requirements (what is and is not verified)

| Statement | Accessible evidence | Status |
|---|---|---|
| Unit: census sector; measure population, distance to the nearest stop and frequency; desert = many people + far and/or low frequency; thresholds (e.g. 500 m) are a justified group decision; report with the 10 most underserved sectors | `Projeto_Desertos_Transporte_resumo_v2` (attached PDF) | Verified in that document |
| Street distance is optional (OpenStreetMap) | Same PDF | Verified |
| The professor requires radial distance (rings) instead of street routes | Only the author's account in conversation. Not in the summary PDF nor in `1Briefing_en.pdf` (which covers the Helipad project, not this one) | Not verified in a document. Treated as a proposal, not as an approved requirement |
| The professor requires a single study area | Only the author's account. Not in the accessible documents | Not verified. The scope approved by the author is the whole municipality |
| The professor wants walking time by radius and by mode, with pins and route | Only the author's account | Not verified. Treated as a proposal |

Confirming with the professor remains useful for the last three rows; none is a requirement until confirmed.

## 3. Distinct results (not equivalent)

| # | Result | Definition | Uses population? |
|---|---|---|---|
| A | Service of the representative point | Binary result per sector: the sector's representative point is or is not within at most R metres of an eligible stop | No |
| B | Territorial coverage of the sector | Fraction of the sector area covered by the UNION of the influence areas (radius R) of eligible stops, with no double counting of overlaps | No |
| R2 | Accessibility per sector | Distance from the representative point to the nearest stop, by mode, and its theoretical conversion into minutes | No |
| R3 | Population-weighted summary | Mean of R2 weighted by `v0001` | Yes |
| R4 | Estimate of people served or underserved | `v0001` × fraction B of the sector, under the uniform-distribution hypothesis (section 7). Aggregate estimate, never an exact count | Yes, plus a hypothesis |
| R5 | Rankings | Two separate rankings (section 8) | One of them |

A and B can diverge: a sector may have its representative point served and still have little area covered, or the opposite. That is why they do not share a label. The population estimate by area fraction uses B, never the binary A. Aggregate territorial coverage (provisional diagnosis) uses B and is labelled "no population weighting, does not represent population inequality".

## 4. Spatial unit, points and interpretation

- Calculation unit: census sector (IBGE 2022), whole municipality. `SITUACAO`, `CD_SIT` (`CD_SITUACAO` in the dictionary) and `CD_TIPO` are kept for separate analyses. Aggregation to district (GeoSampa, 96) in the presentation.
- Representative point: a point inside the polygon (`point_on_surface`, not the centroid). An interior point is not necessarily where the population concentrates. The computed distance is that of the sector's representative point, not the distance walked by all residents.
- Data: `data/processed/ibge_sectors_sao_paulo_epsg31983.gpkg`, in EPSG:31983.

## 5. Distance, metres and minutes

- Proposal (pending approval): straight-line radial distance, in EPSG:31983, as the basis. A route over the OSM pedestrian network only on a sample, to estimate a detour factor and qualify the result, without silently replacing it.
- The "served" classification depends on metres only. Conversion into minutes (distance / speed) is a theoretical conversion with an assumed speed, not a real route time.
- Proposed speeds, not approved: 3.6, 4.8 and 5.4 km/h.
- Sensitivity of the classification (in metres): vary the threshold. Sensitivity of minutes: vary the speed. Varying the speed changes the estimated minutes, not the spatial classification in metres.
- Without an approved speed no minutes are computed. The code prints: "Conversão em minutos não realizada: velocidade de caminhada pendente de aprovação." (Conversion into minutes was not performed: walking speed pending approval.)

## 6. Definition of "served" (no threshold approved)

| Item | Proposal |
|---|---|
| Operational definition | Eligible stop: a stop with scheduled service in the GTFS within the chosen window. Served (A): representative point at most R metres from an eligible stop. Coverage (B): union of the radius-R circles of eligible stops |
| Mode | By mode (bus, metro, rail) and "any mode", reported separately |
| Candidate thresholds | 400, 500, 800 and 1,000 m, compared as scenarios. The summary PDF cites 500 m only as an example of a threshold the group must decide. A possible reference, TO BE VERIFIED at the source before citing: UN SDG indicator 11.2.1; exact source and wording: Desconhecido nos materiais fornecidos |
| GTFS service | The SPTrans feed is frequency-based: 2,268 trips with reference `stop_times` (99,120 rows) and 40,337 rows in `frequencies`. Departures must be derived from `frequencies`. Weekday, time band and minimum departures: to be defined. Publication date and completeness of the feed: Desconhecido nos materiais fornecidos |
| Caveat | Being near a stop does not guarantee adequate service: it does not measure real frequency, crowding, reliability, sidewalks, slopes, crossings, safety or accessibility |

## 7. Population and people estimate

- Verified: the `Setor` tab of the official dictionary defines V0001 as "Total de pessoas" (total people); the field `v0001` exists in the GeoPackage. The text uses "people", as the dictionary does. The dictionary does not document rules for zeros or suppression; none is assumed.
- Uniform-distribution hypothesis (PROPOSED for approval, not authorised by choosing the population analysis): the people of a sector are spread uniformly over its area. Limitations: people concentrate where there are buildings and roads; green or empty areas distort; large and rural sectors are the most affected. An alternative without this hypothesis (addresses or building footprints): availability Desconhecido nos materiais fornecidos.
- If the hypothesis is not approved, R4 is not computed and the population result stays in R3 and in the per-sector rankings.

## 8. Zeros and rankings

Classification of the 412 sectors with `v0001` = 0 ("registered population equal to zero"), by household fields (`v0002` total, `v0003` private, `v0004` collective). Details in `docs/data-validation.md`, section 1.5.

| Category | Rule | Sectors |
|---|---|---|
| A | `v0002` = 0 | 373 |
| B | `v0002` > 0, `v0003` > 0 and `v0004` > 0 | 1 |
| C | `v0002` > 0, `v0003` > 0 and `v0004` = 0 | 32 |
| D | `v0002` > 0, `v0003` = 0 and `v0004` > 0 | 6 |
| Total | | 412 |

(The letters A to D in this table classify zeros and are unrelated to definitions A and B of section 3.)

Original values are preserved; there is no imputation. The meaning of a zero (no people, not collected or suppressed) is not documented and is not assumed.

Rankings (approved): eligibility `v0001` > 0, with no additional cutoff in the initial version; the sector population appears beside the access indicator; two separate rankings with no weights.
- Worst-accessibility ranking: largest distance from the representative point to the nearest eligible stop.
- Ranking by most estimated people affected: largest estimates of underserved people (R4); it exists only if the hypothesis of section 7 is approved.
- No additional small-population cutoff is part of the method. It would be considered only if the author asks for it explicitly; sensitivity may be viewed as an exploratory diagnostic without changing the approved eligibility.
- Tie-breakers (PROPOSAL, to be defined before running the rankings): in the accessibility ranking, distance descending, then `v0001` descending, then `CD_SETOR` ascending; in the people-affected ranking, estimate descending, then distance descending, then `CD_SETOR` ascending. Report the top ten of each ranking and the ties at the boundary.

## 9. Geometries

| Step | State |
|---|---|
| Identified | 3 invalid geometries (ring self-intersection): `355030842000772`, `355030857000168`, `355030858000491`. None empty |
| Controlled repair attempt | Authorised once for a derived copy, postponed and not executed. **Suspended**: needs a new specific authorisation from the author |
| Repair run | No. No repair was applied (`geometry_repaired` = false in the report) |
| Result accepted or set aside for review | Not applicable until there is an attempt. Authorising an attempt is not approving any result: each repair needs review (area before and after, sector, `v0001`) and explicit acceptance, or the sector is set aside for review |

## 10. Sources and checks (summary)

Detailed results in `docs/data-validation.md`.

| Topic | Summary | Status |
|---|---|---|
| IBGE: file and dictionary | Download with size and SHA-256 equal to the API's; dictionary identical in the repository and in the attachment (full SHA-256) | Done |
| `v0001` | "Total de pessoas"; no nulls; consistency with household fields without violations | Done |
| Municipal total | The sum of `v0001` is 11,451,999, equal to the São Paulo City Hall bulletin (secondary source, Nov. 2024, with no IBGE version or reference date). The IBGE primary page, https://www.ibge.gov.br/cidades-e-estados.html?c=3550308, did not open in the review environment and was not consulted | Pending: independent verification at the primary source, with version and date |
| SPTrans GTFS | Structure audited; frequency-based; no `feed_info.txt` | Structure done; date and completeness pending |
| GeoSampa | Four layers inspected; hashes equal to the attachments | Date and licence pending |
| ARTESP and OSM | Located in `releases.json`; not downloaded | Pending; ARTESP depends on confirmation of redistribution |

## 11. Limitations

A stop is not a service; GTFS is scheduled supply, not observed operation; a straight line is not a walking path; the 2022 Census and the transport feeds have different dates; sectors have very different sizes; bus stops may be duplicated by direction; the GTFS metro and rail stops (109 and 104) differ from the GeoSampa stations (94 and 109) and must not be joined by proximity. In texts about neighbourhoods, use "low access". Only fictional personas; no personal data.

## 12. Next actions

1. Author: approve (or change) threshold, speed, service window, radial distance as the basis, the uniform hypothesis and the tie-breakers.
2. Author: decide the treatment of the 3 invalid geometries (specific authorisation needed) and send the IBGE primary total (table, version and reference date).
3. Author: confirm with the professor the unverified requirements of section 2.
4. Implementation: the code in `src/transit_deserts` already implements A, B, the two rankings, audit and exploratory sensitivity, but every dependent step stays blocked until the matching parameter is approved in `config/parameters.yaml`.
5. English mirror: this file (suffix convention; no emoji language folders are created).
