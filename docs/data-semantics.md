# Data semantics

Portuguese mirror: [`data-semantics.pt-BR.md`](data-semantics.pt-BR.md). What each field and output column means, and what it must **not** be read as.

## Input fields (IBGE sector layer, EPSG:31983 after preparation)

| Field | Meaning (source: IBGE dictionary, `Setor` tab, as recorded in `docs/data-validation.md`) | Do not read as |
|---|---|---|
| `CD_SETOR` | Sector identifier, unique | a neighbourhood |
| `CD_MUN` | Municipality code; `3550308` = São Paulo | |
| `v0001` | "Total de pessoas" (total people) | residents at a given hour; a measure of demand |
| `v0002`, `v0003`, `v0004` | Household counts: total, private, collective | people |
| `CD_SIT` / `SITUACAO`, `CD_TIPO` | Situation and type of the sector (urban/rural and others) | a quality grade |

A zero in `v0001` is labelled **"população registrada igual a zero"** (registered population equal to zero). The sources do not say whether it means no residents, not collected or suppressed, so none is assumed. A **missing** value is a different state and is never turned into zero.

## Zero categories (audit only)

| Cat. | Rule on zero sectors | Count recorded |
|---|---|---|
| A | `v0002` = 0 | 373 |
| B | `v0002` > 0, `v0003` > 0, `v0004` > 0 | 1 |
| C | `v0002` > 0, `v0003` > 0, `v0004` = 0 | 32 |
| D | `v0002` > 0, `v0003` = 0, `v0004` > 0 | 6 |

Letters A to D classify zeros and have nothing to do with results A and B below. A zero sector that matches none of the rules would be reported as `unclassified`.

## Output columns (`sector_metrics`)

| Column | Meaning | Limit |
|---|---|---|
| `population_status` | `positive`, `registered_zero` or `missing` | |
| `area_m2` | Sector area in EPSG:31983 | |
| `representative_point_ok` | A representative point was obtained | |
| `dist_nearest_eligible_stop_m` | Straight-line distance, metres, from the representative point to the nearest eligible stop; `inf` if there is none | Not a walking route; not minutes |
| `served_representative_point` | Result A: `true`, `false` or `undetermined` (point or distance unavailable) | Depends on approved threshold and boundary rule |
| `n_eligible_stops_radius` | Eligible stops within the approved radius | |
| `departures_unique_radius` | Departures in the window at those stops, each GTFS run counted once | Scheduled supply, not observed operation |
| `coverage_fraction` | Result B: share of sector area inside the union of stop buffers, 0 to 1 | `NaN` when the geometry is invalid (not repaired) |
| `geometry_valid_for_coverage` | Whether B could be computed | |

An **eligible stop** is a stop with at least the approved number of departures in the approved service window. The window, the count and the radius are pending parameters.

## Rankings

`ranking_accessibility`: sectors with `v0001 > 0`, ordered by largest distance, ties broken by the approved tie-breakers; ties at the cut are reported. `ranking_people_affected`: `estimated_people_unserved = v0001 × (1 − coverage_fraction)`, **only** under the approved uniform-distribution hypothesis; an aggregate estimate, never an exact count. There is no combined score.

## Time columns

None. Minutes are scenarios only (speed decided 2026-12-06, see walking-speed.md); the code message reads: "Conversão em minutos não realizada: velocidade de caminhada pendente de aprovação."
