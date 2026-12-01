# Mac guide (no terminal experience needed)

Portuguese mirror: [`mac-guide.pt-BR.md`](mac-guide.pt-BR.md). Written 2026-11-23.

**Read this first.** Every command below is *prepared*, **not executed** by the author of this package on any Mac. The only earlier run is `src/data/prepare_ibge.py`, reported by Claude in its own review environment. Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária.

Nothing here pushes, publishes, deletes or repairs anything. Copy a command exactly, paste it in Terminal, press **Return**, and read the result before the next step. If something looks wrong, stop and keep the text of the message.

## How to read a step

Each step lists: **Where** (folder), **Command**, **Purpose**, **Needs**, **Creates or changes**, **Overwrite risk**, **Check**, **State**. "State: prepared" means written and reviewed here, never run.

## Which path?

| Path | Steps | Needs internet | Time (guess, not measured) |
|---|---|---|---|
| **Minimum**: see the presentation and run the synthetic tests | 1 to 8 | yes (packages) | 15 to 30 min |
| **Complete**: also rebuild the IBGE layer and audit it | 1 to 12 | yes (packages + 90 MB archive) | 30 to 60 min |
| Blocked by decisions | 13 | no | depends on you |
| Needs your specific authorization | 14 | | |

## Part A: get ready (available immediately)

**Step 1. Open Terminal.** Press `Command + Space`, type `Terminal`, press Return. A window with a line ending in `%` appears. Where: anywhere. Creates: nothing. State: prepared.

**Step 2. Go to your repository folder.** Where: you will tell Terminal. I do not know where you keep it.
Type `cd ` (the letters c, d and one space), then **drag the repository folder from Finder into the Terminal window** (the one that contains `README.md` and the `src` folder) and press Return.
Check: type `ls` and Return. You should see `README.md`, `src`, `data`, `docs`. Creates: nothing. State: prepared.

**Step 3. See the current state of your repository.**
```bash
git status
```
Purpose: know what is already changed before adding files. Creates: nothing. Check: it prints the branch name and a list (or "nothing to commit"). If it lists changes you did not expect, stop and write them down. State: prepared.

**Step 4. Add the update files.** The update package (`transit-desert-mapper_update_vs_32acacd.zip`) holds only new or modified files.
First look inside without changing anything. Put the ZIP in your Downloads folder, then run:
```bash
unzip -l ~/Downloads/transit-desert-mapper_update_vs_32acacd.zip | head -80
```
Then copy the files in. Easiest and safest: double-click the ZIP in Finder, open the extracted folder, select everything inside, and **drag it onto your repository folder holding the Option key**. Finder will ask what to do about existing files: choose **Merge** (not Replace). Files that will be **overwritten** because they already exist: `README.md`, `pytest.ini`, `requirements.txt`, `docs/data-validation.md`, `docs/methodology_proposal_pt.md`, `assets/dataset-sources-and-downloads.md` (full list in `docs/migration-and-removals.md`). Nothing else you own is touched. Hidden folders (`.github`, `.devcontainer`) and `.gitignore` do not show in Finder: press `Command + Shift + .` to reveal them, and check that they were copied.
Check:
```bash
git status
```
You should see the modified files above and many new ones. To look at a change before keeping it: `git diff README.md`. To undo one file: `git restore README.md` (this restores the old version of that file only). State: prepared.

**Step 5. Check Python 3.12.**
```bash
python3.12 --version
```
Expected: `Python 3.12.x`. If it says "command not found", install Python 3.12 from the official Python site (python.org, Downloads, macOS installer), open the installer and follow it, then close and reopen Terminal and run the command again. The project requires 3.12 (`runtime.txt` says `python-3.12`). Creates: nothing (the installer is an installation on your Mac, your choice). State: prepared.

## Part B: minimum path

**Step 6. Create an isolated environment and install the packages.** Where: repository folder.
```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```
Purpose: install the libraries in a private folder `.venv`, not on your whole Mac. Needs: internet. Creates: `.venv/` (ignored by Git, safe to delete later). Overwrite risk: none. Check: your prompt now starts with `(.venv)`; the last command ends without the word `ERROR`. If an `ERROR` mentions a package version, copy the whole message: versions were written from what exists on PyPI but **not tested together**. State: prepared.
Each time you open a new Terminal window later, run `cd` (step 2) and `source .venv/bin/activate` again.

**Step 7. List the tests, then run them.**
```bash
python -m pytest --collect-only -q
python -m pytest
```
Purpose: first see that the tests are found, then run unit and integration tests on **synthetic** data (the real-data test is skipped by default). Creates: `.pytest_cache/`. Check: the end of the output shows a line like `N passed`. Failures are possible: the tests were written but **never run**. Copy the failing names and messages; do not edit rules to make them pass. State: prepared (first run will be the first ever).

**Step 8. Look at the presentation and the status.**
```bash
open presentation/index.html
python -m transit_deserts status
```
The first command opens the slides in your browser: press `?` for keys, `P` for the Insight panel (spoken text per slide), the ◀ ▶ buttons sit beside it, `L` for language. The second prints which parameters are approved (all start as `pending`). Check: the slides open and `N` shows notes. State: prepared; the presentation was **not** opened in a browser by the package author.

## Part C: complete path (needs a download)

**Step 9. Get the IBGE archive (90,006,177 bytes).** In your browser open:
`https://github.com/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases/download/data-v1/SP_setores_CD2022.tar.gz`
and move the downloaded file to `data/raw/IBGE/` inside the repository. Check its fingerprint:
```bash
shasum -a 256 data/raw/IBGE/SP_setores_CD2022.tar.gz
```
Expected: `80134794eed52e47650bb2fd65f19ad294eacd130b22879a2e432b5a7f35173c`. Different means a different or damaged file: stop. Creates: the archive (ignored by Git). State: prepared; the link was checked from the review environment.

**Step 10. Extract only the GeoPackage (never overwrites).**
```bash
tar -xzk -f data/raw/IBGE/SP_setores_CD2022.tar.gz -C data/raw/IBGE SP_setores_CD2022.gpkg
```
Creates: `data/raw/IBGE/SP_setores_CD2022.gpkg`. The `-k` flag keeps an existing file. Check: `ls -lh data/raw/IBGE`. State: prepared.

**Step 11. Run the IBGE preparation.**
```bash
python src/data/prepare_ibge.py
```
Purpose: keep only São Paulo municipality (3550308), reproject to EPSG:31983, write `data/processed/ibge_sectors_sao_paulo_epsg31983.gpkg` and a JSON report. Creates: those two files in `data/processed/`. Overwrite risk: none, the script refuses to overwrite. Check: it logs 27,301 sectors. **Then record the result** (Part F). If it works, the sentence "Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária." becomes obsolete and you should update the docs. State: prepared; earlier run only in Claude's environment.

**Step 12. Audit the sectors and run the real-data check.**
```bash
python -m transit_deserts audit
python -m pytest -m real_data tests/real_data
```
Creates: `reports/audit/sector_audit.json`, `reports/audit/zero_population_sectors.csv`. Check: the real-data tests compare with the recorded figures (27,301 sectors; sum of `v0001` 11,451,999; 412 zero sectors as 373/1/32/6; three invalid geometries). A mismatch does not say which side is wrong: check file versions first. Repeating the audit needs `--overwrite`. State: prepared.

## Part D: blocked by methodological decisions

**Step 13. Metrics, rankings, map, exploratory scenarios.** These stop with `BLOCKED` until you approve parameters in `config/parameters.yaml`. Each parameter has `value`, `status` and `approved_on`: set all three only when you have decided and written the reason. Needed: `served_threshold_m`, `distance_boundary`, `service_window`, `frequency_role` (metrics); `ranking_distance_basis`, `ranking_tie_breakers` (accessibility ranking); plus `uniform_distribution_hypothesis` (people ranking). Without `walking_speed_kmh` no minutes are computed, by design. Then:
```bash
python -m transit_deserts metrics
python -m transit_deserts rankings
python -m transit_deserts map
open data/processed/map/index.html
```
Do not run these before deciding. State: blocked (decisions), not executed.

## Part E: needs your specific authorization

**Step 14. Geometry repair.** Suspended. Not in this guide. Ask explicitly if you want it. Also not in this guide: `git commit`, `git push`, Releases, deployment. Do these only after you reviewed the changes, and never push `.venv`, raw data or `data/processed`.

## Optional: notebooks (the app lives in the [FabiWay repository](https://github.com/Mindful-AI-Research/5-project-ai-ml-geospatial-FabiWay-app))

```bash
python -m pip install -r requirements-notebooks.txt
python -m jupyterlab notebooks/
```
Notebooks have empty outputs by design.

## Part F: record what happened

Copy this table into a note and fill it. It is the evidence that replaces "pending".

| Step | Date | Result (ok / error) | Copy of the message if error |
|---|---|---|---|
| 6 install | | | |
| 7 tests | | N passed / N failed | |
| 8 slides | | | |
| 11 prepare_ibge | | sectors counted | |
| 12 audit + real-data | | | |

## What not to run

`rm -rf` anything; `git push`; `git reset --hard`; `sudo` anything; any command copied from a website without reading it; geometry repair.
