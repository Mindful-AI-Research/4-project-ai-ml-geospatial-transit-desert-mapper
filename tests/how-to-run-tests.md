# How to run the tests of both repositories (step by step for beginners)

Portuguese mirror: [`how-to-run-tests.pt-BR.md`](how-to-run-tests.pt-BR.md). Written 2026-12-24.

**What it is for.** An automated test is a "checker" that confirms the code still does what it should. Here you run the checker of both repositories and write down how many tests passed.

**Notice.** These commands were written and reviewed, but this page records no run. The real result is what appears on your computer. A test result does not measure transport service quality and does not replace field assessment.

## Before you start: what `<REPO_FOLDER>` means

Every folder path in this guide appears as `<REPO_FOLDER>`. It is only a placeholder. **You do not type that text.** In Terminal you will drag the folder from Finder into the window, and the correct path is typed for you. This way the guide works on any computer, in any folder.

The two repositories:

| Repository | Folder name | What it is |
|---|---|---|
| 4 | `4-project-ai-ml-geospatial-transit-desert-mapper` | the calculation (pipeline), notebooks, tests and decks |
| 5 | `5-project-ai-ml-geospatial-FabiWay-app` | the Streamlit app |

**Golden rule:** tests always run from the **top folder** of the repository (the one with `README.md`), never from inside the `tests/` folder.

## Part 1. Repository 4 (Transit Desert Mapper)

**Step 1. Open Terminal.** Press `Command + Space`, type `Terminal` and press Return.

**Step 2. Go into the repository 4 folder.**
Type `cd ` (the letters c, d and one space) and **drag the repository 4 folder from Finder into the Terminal window**. Press Return.

Check:
```bash
ls
```
You should see `README.md`, `src`, `tests`, `config`, `pytest.ini`. If you do not, you are in the wrong folder: go back to Step 2.

**Step 3. Check Python.**
```bash
python3.12 --version
```
It should print `Python 3.12.x`. If it says "command not found", install Python 3.12 from python.org (Downloads, macOS installer), close and reopen Terminal, and try again.

**Step 4. Create the project's private "little room"** (called a virtual environment). You do this once per repository.
```bash
python3.12 -m venv .venv
```

**Step 5. Step into the room.**
```bash
source .venv/bin/activate
```
The start of the line now shows `(.venv)`. If it does not, Step 5 did not work.

**Step 6. Install the pieces the tests need.**
```bash
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```
This can take a few minutes. A lot of text on screen is normal.

**Step 7. Run the tests and keep a copy of the result on your Desktop (outside the repository).**
```bash
python -m pytest -q 2>&1 | tee ~/Desktop/pytest_repo4.txt
```
The result shows on screen and a copy is saved as `pytest_repo4.txt` on your Desktop.

**Step 8. Read the last line.**
- Expected, with all files of package version 3 applied: **145 passed, 5 skipped**.
- If you have not applied the package yet, expect **129 passed, 5 skipped**.
- `skipped` is normal: 5 `real_data` tests are skipped when the real data layer is absent. That is not an error.
- `failed` is what matters: write down the test name.

**Step 9. Leave the room.**
```bash
deactivate
```

## Part 2. Repository 5 (FabiWay App)

Do everything again, **but in the repository 5 folder**. Each repository has its own `.venv`. Do not reuse the one from repository 4.

**Step 10.** Open a new Terminal window (or run `deactivate` first). Type `cd `, drag the **repository 5** folder in and press Return. Check with `ls`: you should see `app`, `tests`, `README.md`, `pytest.ini`.

**Step 11. Create and activate the environment.**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Step 12. Install.**
```bash
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

**Step 13. Run the tests and save the result.**
```bash
python -m pytest -q 2>&1 | tee ~/Desktop/pytest_repo5.txt
```

**Step 14. Read the last line.** The last recorded run (2026-12-01) gave **17 passed**. With the latest app changes the number can be higher. Any number is fine as long as there is no `failed`. Write down the exact number and today's date.

**Step 15. Leave.**
```bash
deactivate
```

## When something goes wrong

| What you see | What it means | What to do |
|---|---|---|
| `command not found: python3.12` | Python 3.12 is not installed | Install from python.org and open a new Terminal |
| `No module named pytest` or `No module named geopandas` | The room is not active or the install did not finish | Run `source .venv/bin/activate`, then Step 6 or 12 again |
| `no tests ran` or `file or directory not found: tests` | You are in the wrong folder | Run `pwd` and `ls`; go back to Step 2 or 10 |
| Many `skipped` beyond 5 | Package files are missing (for example the decks in `presentation/`) | Check that you applied the version 3 zips |
| `failed` | A test did not pass | Copy the test name and the red text and send it to me |
| `externally-managed-environment` | You tried to install outside `.venv` | Check for `(.venv)` at the start of the line |

Nothing here deletes, publishes or repairs files. If you get stuck, close Terminal: no project file was changed, only the `.venv` folder was created, which `.gitignore` should ignore (check with `git status`).

## What to send me

1. The files `pytest_repo4.txt` and `pytest_repo5.txt` from your Desktop, or just the last line of each (for example `145 passed, 5 skipped in 12.3s`).
2. The date you ran them.

With that I update the tests line of the READMEs, the test slides of the decks and the repository 5 badge.
