# Test and execution status

Portuguese mirror: [`test-status.pt-BR.md`](test-status.pt-BR.md). Updated 2026-12-18. This file separates what was run from what was not.

## Latest verified run

| Item | Result |
|---|---|
| Date | 2026-12-18, after the patch that approves 500, 800 and 1,000 m (126 passed before the patch) |
| Command | `PYTHONPATH=src python -m pytest -q --ignore=tests/unit/test_presentation_static.py` |
| Result | **129 passed, 5 skipped** |
| Unit (`tests/unit`) | 117 passed |
| Integration (`tests/integration`) | 12 passed |
| Real data (`tests/real_data`) | 5 skipped when the real layer is absent in the environment; they run on the author's machine |
| Environment | Python 3.12, copy of the repository at commit `df0b8e8` plus the patch |

The count is the one reproduced by Claude in a clean copy of the repository. The author's own runs are recorded in `reports/tests/` when saved there.

## Known limits

| Limit | Why it matters | Action |
|---|---|---|
| `tests/unit/test_presentation_static.py` fails at collection: it reads `presentation/index.html`, which no longer exists | Without `--ignore`, `pytest` stops with an error | Rewrite it for the current decks or remove it |
| `.github/workflows/tests.yml` prepared, **not yet run on GitHub** | CI status is unknown until the first run | Push, open the Actions tab, record the result here |
| Notebooks 00 to 05 executed by the author in Google Colab | Outputs live in `notebooks_outputs/` | Keep them next to the notebooks |

## Vocabulary

| Word | Means here |
|---|---|
| Written | The file exists |
| Executed | `pytest` ran it |
| Passed / failed / skipped | Results of an execution, with date and command |

## How to run

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
PYTHONPATH=src python -m pytest -q --ignore=tests/unit/test_presentation_static.py
```

A failing test is information, not a verdict on the method. Fix the test or the code; never weaken a rule (approval gate, missing ≠ zero, no score column, no minutes).

Analytical result based on open data, subject to error; does not measure service quality nor replace field assessment.
