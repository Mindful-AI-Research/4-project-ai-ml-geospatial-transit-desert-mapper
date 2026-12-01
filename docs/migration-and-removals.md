# Old paths, replacements and proposed removals

Portuguese mirror: [`migration-and-removals.pt-BR.md`](migration-and-removals.pt-BR.md). **Nothing was deleted, moved or renamed.** Removal lines are proposals for the author to apply by hand, after review.

## Replacements (new file added; old file kept)

| Old path (in the repository at `32acacd`) | New path | Why | Duplicate active config? |
|---|---|---|---|
| `.github/workflow/*.yml` (singular folder) | `.github/workflows/ci.yml` (plural) | GitHub only reads `.github/workflows/`. The four old files in the singular folder have never run | After the new files are added, `ci.yml` is the only active workflow. The old folder stays inert |
| `.github/workflow/pages.yml` | `.github/workflows/pages.yml` | Same content moved to the folder GitHub reads. It triggers only on `site/**`, which does not exist, so it stays dormant | Active but dormant. Nothing deploys unless `site/` is created |
| `devcontainer.json` (repository root) | `.devcontainer/devcontainer.json` | Codespaces and VS Code read `.devcontainer/`; the root file points to `apps/streamlit_app/app.py`, which does not exist, and uses Python 3.11 | Old one is inert |
| `README.md` (links to `README.pt_BR.md`, which does not exist) | `README.md` rewritten and `README.pt-BR.md` added | Broken language button; Helipad-hosted look removed; status table added | The old text is in Git history |
| `requirements.txt` | `requirements.txt` (modified), `requirements-dev.txt`, `requirements-notebooks.txt` | Unused libraries removed from runtime (scikit-learn, matplotlib, requests); test tools moved to dev | Single runtime file |
| `pytest.ini` | `pytest.ini` (modified) | Adds `pythonpath = src`, markers, and skips `real_data` tests by default | Single file |
| `docs/methodology_proposal_pt.md`, `docs/data-validation.md`, `assets/dataset-sources-and-downloads.md` | Same paths, modified | Documentary corrections (repair suspended; no extra cutoff; execution state) | |

## Proposed removals (not done)

| File | Reason | Risk if removed |
|---|---|---|
| `.github/workflow/python-app.yml`, `python-package-macOS.yml` | Boilerplate replaced by `ci.yml`; never ran | None known |
| `.github/workflow/publish-python-package.yml` | PyPI publish workflow for a project that is not a package. **Not migrated** on purpose, so nothing can publish | None known |
| `.github/workflow/pages.yml` | Copy now lives in `workflows/` | None |
| `devcontainer.json` (root) | Replaced by `.devcontainer/devcontainer.json` | None |

## Unchanged on purpose

`src/data/prepare_ibge.py`, `data/raw/*`, `packages.txt`, `runtime.txt`, `LICENSE.md`, `assets/brand/*`, the `briefing/` folder, `reports/validation/ibge_sectors_sao_paulo_report.json`.

## Not carried over from the earlier kit

`min_population: 150`, `fillna(0)` for population, a single study region, a combined score, unapproved thresholds, old result CSVs, language folders with emoji.

## Pending mirrors

`docs/data-validation.md` (English) still needs `docs/data-validation.pt-BR.md`; the catalog `assets/dataset-sources-and-downloads.md` and `data/raw/IBGE/README.md` still need Portuguese mirrors. Not written in this package.

## App moved to its own repository (2026-11-28)

The viewer now lives in [FabiWay](https://github.com/Mindful-AI-Research/5-project-ai-ml-geospatial-FabiWay-app). In this repository, remove by hand if already uploaded: `app/app.py`, `app/i18n.py`, `tests/unit/test_i18n.py`. `requirements.txt` no longer lists `streamlit`; `ci.yml` and `.devcontainer/devcontainer.json` no longer mention the app. The new `app-bundle` stage (`python -m transit_deserts app-bundle`) writes the folder the app reads.
