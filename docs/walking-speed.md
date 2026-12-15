# Walking speed: decision record

**Status:** decided by the author on 2026-12-06 (supervising professor left the choice to the author as part of the assessment).
**Scope:** a scenario for converting a straight-line distance into walking minutes. It is **not** a measured result and **not** a route.

## Decision

| Scenario | Speed | 400 m | 1,000 m | Role |
|---|---|---|---|---|
| Slow | 3.6 km/h (1.0 m/s) | 6.7 min | 16.7 min | Reduced mobility, older adults; sensitivity |
| **Central** | **4.8 km/h (1.33 m/s, 80 m/min)** | **5.0 min** | **12.5 min** | **Planning premise (adopted)** |
| Fast | 5.4 km/h (1.5 m/s) | 4.4 min | 11.1 min | Optimistic limit; sensitivity |

Formula: `t (min) = d (m) ÷ (v (km/h) × 1000 ÷ 60)`. Example: 400 ÷ (4.8 × 1000 ÷ 60) = 400 ÷ 80 = 5.0 min.

## Why this choice

1. One value hides an assumption; three values show how much the answer depends on it (sensitivity analysis).
2. 4.8 km/h is, as far as the author knows, a conventional value in walking-accessibility planning, so it is easy to justify.
3. The slow scenario keeps the people most dependent on public transport in view, in line with the human-centered approach of the project.

## Limits (must accompany every minute shown)

- Values are conventional premises from the planning literature, **not measured in São Paulo**. The specific citation still has to be verified before it is quoted (unknown in the provided materials).
- The distance is a straight line (EPSG:31983). It ignores slopes, crossings, sidewalk condition and safety.
- Time by bus, train or subway is **not** estimated: it needs routing and timetables (only the SPTrans bus feed is in the project).
- Every minute value is labelled "scenario"; none is a result.

## Open item

The pipeline configuration still has to receive the value (`parameters.yaml`) and the tests re-run before minutes are produced by code. Until then minutes appear only as labelled scenarios in the presentation and documents.
