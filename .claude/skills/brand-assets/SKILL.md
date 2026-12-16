---
name: brand-assets
description: Skill for choosing, locating and validating brand images (title SVGs and dividers) for any project. Reads assets/brand/BRAND.md, returns the exact raw.githubusercontent.com address and commit for each image, and checks that every address is correct. Use whenever a notebook, README, report or slide needs a title image or a divider, or when a new brand file is added.
---

# 🇬🇧 Brand Assets Skill

## When to use this skill

Use it when the task is any of these, in any project:
- A notebook header (🇬🇧 or 🇧🇷) needs its two title images.
- Any cell, README or report needs an opening or closing divider.
- A new SVG is added to `assets/brand/` and must be registered.
- An image address looks wrong, is a /blob/ link, or points to an old commit.

Do not use it for: writing the text of cells, changing notebook structure, or editing code. For cell structure, use the notebook-formatting-skill.

## Generic version or project version

- Generic version (installed at `~/.claude/skills/brand-assets/`): use it in any project. It contains only rules and no addresses, so it never leaks one project's images into another.
- Project data (`assets/brand/BRAND.md` inside each repository): holds the project name, raw base address, file names and commits. This is the only place where addresses live.
- If a project has no `BRAND.md`, stop and ask the user for the data. Never reuse another project's addresses.
- Keep one copy of each rule. Do not keep two skills with the same name.

## Which brand element goes where

| Item / Where it goes | Image to use |
| --- | --- |
| Notebook header in 🇬🇧 English | `title.svg`, then `title-fabiway-indigo.svg`, opening divider, closing divider |
| Notebook header in 🇧🇷 Portuguese | `title.svg`, then `title-fabiway-indigo.svg`, opening divider, closing divider |
| Step cell | No title image. Opening divider and closing divider |
| Conclusion cells | No title image. Opening divider and closing divider |
| ZIP export step | Same as a step cell |
| Any item not listed here | Ask the user which image to use. Do not guess |

# Rules

- Read `assets/brand/BRAND.md` before answering. It is the only source for file names, addresses and commits.
- Never invent an address, a file name or a commit. If one is missing, use the placeholder PASTE_HERE_THE_RAW_ADDRESS_OF_THE_<ITEM>_IN_<LANGUAGE> and say so.
- Always use raw.githubusercontent.com addresses, never /blob/ links. Convert a /blob/ link to raw and tell the user.
- Always pin an image to its commit, as in <raw base>/<commit>/assets/brand/<file>. Never use a branch name such as main.
- Every header cell (🇬🇧 and 🇧🇷) starts with two images, always in this order and with nothing above them: first `title.svg` (width="1200%", alt="Title"), then `title-fabiway-indigo.svg` (width="1000", alt="Fabiway title"). Both use the commit listed in `BRAND.md`. Both language cells use the same two images.
- Never rename or move files in `assets/brand/`. Existing addresses depend on those paths.
- Never use dashes of the em or en kind (— or –) in text you write.
- Language labels: 🇧🇷 for Brazilian Portuguese (pt-BR) and 🇬🇧 for English (en).

# How to build an image line

Build the line from the BRAND.md row, with no changes to the address:

    <img src="<raw base>/<commit>/assets/brand/<file>" width="100%" alt="<short description>">

Use a short, meaningful alt text such as "divider" for dividers. For the two title images, keep the alt texts "Title" and "Fabiway title".

# How to register a new image

1. Add the SVG to `assets/brand/` without renaming it after it is committed.
2. Copy the commit hash that added the file (full 40 characters).
3. Add one row to the table in `BRAND.md` with: use, file name, commit.
4. Say which items (see the table above) the new image applies to.

# BRAND.md template

    # Brand assets

    - Project: <project name>
    - Raw base: https://raw.githubusercontent.com/<org>/<repo>/<commit>/assets/brand/<file>

    | Use | File | Commit |
    | --- | --- | --- |
    | Title, first image (both header cells) | <file> | <40-character commit> |
    | Title, second image (both header cells) | <file> | <40-character commit> |
    | Opening divider | <file> | <40-character commit> |
    | Closing divider | <file> | <40-character commit> |

# Checks before delivering

1. Does every address start with https://raw.githubusercontent.com/ and contain a 40-character commit?
2. Is there any /blob/ link or branch name in an address?
3. Do both header cells start with the two title images in the right order?
4. Do all file names match the BRAND.md table exactly?
5. Was any file renamed, moved or invented?
6. Is any placeholder still left? If yes, tell the user which one.
7. Is there any em or en dash in the new text?
