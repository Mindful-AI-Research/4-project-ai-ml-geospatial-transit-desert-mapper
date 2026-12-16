---
name: notebook-formatting-skill
description: Skill for formatting Colab notebooks (nbk) of any project with bilingual Markdown cells (🇬🇧 EN and 🇧🇷 PT-BR), SVG headers, step explanations before each code cell, a conclusion, and a final ZIP export cell. Reads project images and names from assets/brand/BRAND.md. Use whenever the user asks for a notebook header, step explanations, a conclusion, or an output export.
---

# 🇬🇧 Notebook Formatting Skill

## When to use this skill

Use it when the task is any of these, in any project:
- Create or revise a notebook header (🇬🇧 and 🇧🇷 cells).
- Write the step explanation cell that goes before a code cell.
- Write the conclusion cells.
- Add the final ZIP export step.

Do not use it for: editing code, fixing paths, changing the README, or writing documentation outside notebooks.

## Which brand element goes where

| Item / Where it goes | Image to use |
| --- | --- |
| Header cell in 🇬🇧 English | Title SVG in English, then opening divider, closing divider at the end |
| Header cell in 🇧🇷 Portuguese | Title SVG in Portuguese (its own file), then opening divider, closing divider at the end |
| Step cell (both languages in one cell) | No title image. Opening divider after the `#` title, closing divider at the end |
| Conclusion cells (🇬🇧 and 🇧🇷) | No title image. Opening divider after the `#` title, closing divider at the end |
| ZIP export step | Same as a step cell |

The file names, addresses and commits for each image come from `assets/brand/BRAND.md`. Never type them from memory.

## Generic version or project version

- Generic version (installed at `~/.claude/skills/notebook-formatting-skill/`): use it in any project that has its own `assets/brand/BRAND.md`. It holds only the rules, so it works everywhere.
- Project version (this repository, `.claude/skills/notebook-formatting-skill/`): use it only while working inside this repository.
- If a project has no `BRAND.md`, stop and ask for the images before building any cell.
- Keep one copy of each rule. Do not keep two skills with the same name, so the same task never has two sets of rules.

# General rules

- Deliver everything as Markdown cells ready to copy and paste, each inside a block fenced with 5 backticks.
- Never change code, file names, folder names, field names or paths. If you find a problem, point it out and ask. Do not fix it on your own.
- Read the open notebook page before answering. Never claim that something was pasted or executed without seeing it.
- Use only values that appear in the real outputs. Write that values matched only if the current run was compared with the recorded values.
- Never use dashes of the em or en kind (— or –) in cell text. Use a comma, period, colon or parentheses. Exception: terms that already exist in the notebook, such as "A–D", change only when the user asks.
- Language flags, always: 🇧🇷 for Brazilian Portuguese (pt-BR) and 🇬🇧 for English (en). Use them in every language title and subtitle. Never swap them and never use another flag.
- Every cell title uses a single `#`. Numbered sections of the header use `###`.
- Never use three backticks inside a Markdown cell, because Colab splits the cell when pasted. For folder trees, indent by 4 spaces.
- Never use `|` inside table text. Use `/`.
- Always paste the Markdown source, never the rendered text.
- Use `<br>` for spacing between blocks. "Expected" goes in a blockquote with ✅.

# Project data

Before building any cell, read `assets/brand/BRAND.md` in the project repository. It gives the project name, the raw base address, the title SVGs (one per language) and the two dividers, each with its commit. Never invent addresses or commits. If the file does not exist, ask the user for the data. If the title SVG of a language is missing, use a clear placeholder (PASTE_HERE_THE_RAW_ADDRESS_OF_THE_TITLE_IN_<LANGUAGE>) and say so.

Always use raw.githubusercontent.com URLs, never /blob/. Each language uses its own title SVG. Never repeat the same title in both cells.

# 1. Header (two separate cells: 🇬🇧 English first, 🇧🇷 Portuguese second)

Order in each cell: title image, `# 🇬🇧 NN · Title` (or `# 🇧🇷 NN · Title`), opening divider, `<br>`, warning (`⚠️ **Disclaimer.**` or `⚠️ **Aviso.**`), `<br>`, blockquote with **Status** (or **Situação**) holding the date of the last run, `<br><br>`, sections 1 to 9 separated by `<br>`, `<br>` and the closing divider.

Sections: 1 Purpose / Objetivo, 2 Why it matters / Por que isso importa, 3 What it generates / O que gera, 4 Inputs / Entradas, 5 Outputs / Saídas (table: output, where it appears, saved to file?), 6 Folder structure / Estrutura de pastas (indented, no triple backticks), 7 How to run / Como executar, 8 Step map / Mapa dos passos (table: cell, reads, produces; include the ZIP row), 9 Glossary / Glossário.

Update the Status date whenever the outputs are regenerated.

# 2. Steps (one cell per step, before the code cell, both languages in the same cell)

    # 🇬🇧 Step N · <title EN> / 🇧🇷 Passo N · <title PT-BR>

    <opening divider>

    <br>

    ### 🇬🇧 English
    **What this cell does.** ...
    **Input:** ... **Output:** ...
    > ✅ **Expected.** ...
    (Interpretation / Validation checks / Next, when they exist)

    <br>

    ---

    <br>

    ### 🇧🇷 Português
    **O que esta célula faz.** ...
    **Entrada:** ... **Saída:** ...
    > ✅ **Esperado.** ...

    <br>

    <closing divider>

Number the steps in the order of the code cells. After pasting, delete the old explanation cell and any loose text that repeats the Interpretation / Validation checks below the outputs.

# 3. Conclusion (two separate cells, at the end of the notebook)

`# 🇬🇧 Conclusion and theory note` and `# 🇧🇷 Conclusão e nota teórica`, opening divider, paragraphs separated by `<br>`, closing divider.

# 4. Final step: ZIP of the outputs

Pack only what the notebook generated, with the same names and paths. Write the ZIP outside the repository (/content/notebook_NN_outputs.zip), print each file name and size, and download it with files.download. Do not include downloaded files or the clone. If there are audit files, include them with the same path.

# 5. Checks before delivering

1. Are the names and paths in the explanations identical to those in the code?
2. Is there a duplicated explanation, or an old cell with both languages mixed?
3. Does any code cell contain loose text?
4. Does the Status date match the current run?
5. Does the table in section 8 list every step, including the ZIP?
6. Is there any em or en dash in the new text?
7. Does every language label use 🇧🇷 (pt-BR) and 🇬🇧 (en), with no swap?
8. Did every image address come
