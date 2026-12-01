# Tools evaluated

Portuguese mirror: [`tools-evaluation.pt-BR.md`](tools-evaluation.pt-BR.md). Evaluated 2026-11-19 and 2026-11-23 by reading sources only. **Nothing was installed or run.** Installation commands are in [`development-tools-setup.md`](development-tools-setup.md) (kept as inspected, not installed). Decisions belong to the project owner.

| Tool | What the sources say | Fit for this project | Licence | State |
|---|---|---|---|---|
| Humanizer (`blader/humanizer`, commit `a32f244`) | Skill for editing prose so it reads naturally; documented install as a Claude Code plugin | Optional, for final wording of READMEs and the report. Never on code, paths, field names or numbers. Not a way to evade AI detectors | MIT (repository file) | Inspected, install pending |
| Grill Me (`grill-me`, in `mattpocock/skills`, commit `abeeaf9`) | Calls the `grilling` skill: rounds of numbered questions with a recommended answer; runs only when invoked | Useful to stress-test the pending decisions (threshold, window, hypothesis) one by one with the author | MIT | Inspected, install pending |
| Matt Pocock Skills (`mattpocock/skills`) | Collection of engineering skills (contains Grill Me) | Optional. Choose one install method per agent or each skill appears twice | MIT | Inspected, install pending |
| VoiceStudio (`debpalash/VoiceStudio`, commit `f08b69c`) | Desktop app with a local backend; pt-BR option; no documented speech-synthesis endpoint found in what was read | Not needed: the presentation is delivered without audio. Optional later for narration | **AGPL-3.0-only** for the app; model terms separate and marked non-commercial for some engines; voice cloning only with the owner's permission | Evaluated, integration **not** pursued |
| ScrollCraft (`nateherkai/scroll-craft`, per the skillsllm.com listing) | Agent skill for scroll-driven websites; JavaScript; install by cloning or as a plugin | Not used. The presentation is a plain keyboard-driven slide deck; scroll effects would add motion without evidence and a dependency | Not stated on the listing page; check the repository | Found; not inspected at repository level |
| Laya | Searches return several unrelated products (an open-source Slack/Gmail action tool, a model on a gateway, a mobile app, others) | Cannot say which one was meant | Desconhecido nos materiais fornecidos | **Not identified.** Needed: the exact link from the author |

## Reference studied: HabitSync presentation (`agentb_-voice.html`)

Read as a design and mechanism reference only. Observed: a single HTML file with inline React, speaker notes shown as an overlay in the same window (no separate presenter view), browser text-to-speech with an unofficial Google Translate TTS fallback, a Google Fonts link, a Netlify script and an embedded MP3. **Not reused:** its content, brand, music, external scripts and the unofficial TTS endpoint. This project's presentation uses plain JavaScript, system fonts, no audio and no external request.

## Reference studied: Helipad presentation and README

Used for structure only (language buttons, section order). No Helipad data, images, dividers, results or safety warnings were copied.

## Recommendation

Adopt none of these as a dependency. If the author wants help with wording, Humanizer is the lowest-risk option; if she wants to settle the open decisions, Grill Me fits. Both require her to install them herself after reading the commands in `development-tools-setup.md`.
