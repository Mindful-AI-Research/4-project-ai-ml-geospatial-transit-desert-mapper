# Test and execution status

Portuguese mirror: [`test-status.pt-BR.md`](test-status.pt-BR.md). Written 2026-11-23. This file separates what exists from what happened. **No test was executed.**

## Vocabulary

| Word | Means here |
|---|---|
| Written | The file exists |
| Reviewed | Read again by a person or by the author of this package |
| Collected | `pytest` listed the tests without errors. **Not done** |
| Executed | `pytest` ran them. **Not done** |
| Passed / failed / skipped | Results of an execution. **None exist** |

## What was actually done (2026-11-23, review environment, not the author's Mac)

| Check | Result | What it proves | What it does not prove |
|---|---|---|---|
| `ruff check --select F,E9` on `src`, `tests`, `app` | No findings | No syntax errors, undefined names or unused imports | That any test passes or that logic is right |
| Python `ast.parse` on every test file | Parsed | Syntax | Anything about behaviour |
| JSON parse of the 3 notebooks | Valid; no outputs | Structure | That cells run |
| YAML/JSON parse of `config/*.yaml`, workflow, devcontainer | Parsed | Structure | That GitHub accepts the workflow |

Static inspection is not a browser run or a test run.

## Not done

Installing dependencies; `pytest` (collection or execution); running the pipeline, the notebooks, the app, or `prepare_ibge.py`; opening the HTML files in a browser; GitHub Actions run.

## Test inventory (written)

| Folder | Files | Data |
|---|---|---|
| `tests/unit/` | `test_config`, `test_validation`, `test_gtfs`, `test_spatial`, `test_metrics`, `test_rankings`, `test_audit`, `test_sensitivity`, `test_app_bundle`, `test_presentation_static` | Small synthetic fixtures (`SYN_*` ids) |
| `tests/integration/` | `test_pipeline_synthetic` | Synthetic GeoPackage and GTFS zip in a temporary folder |
| `tests/real_data/` | `test_real_sectors` | Real layer; skips if absent; compares with the recorded figures (27,301 sectors; sum 11,451,999; 412 zeros as 373/1/32/6; 3 invalid ids) |

The 16 tests of the earlier kit were **not** brought over: they encoded a minimum population, a combined score and a single region, which contradict approved decisions.

## Expect on the first real run

Tests were written without being run, so some may fail for reasons of detail (a pandas version behaviour, a message text). A failure is information, not a verdict on the method. Fix the test or the code, not by weakening a rule (approval gate, missing ≠ zero, no score column, no minutes).

## How to run (on the Mac)

See [`mac-guide.md`](mac-guide.md), steps 5 and 6.
