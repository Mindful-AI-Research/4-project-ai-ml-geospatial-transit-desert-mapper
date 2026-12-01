# Development Tools Setup

**Status: INSPECTED, NOT INSTALLED.** No command in this document has been executed by the author of this file. Installation, configuration and verification are pending on the project owner's machine.

## Inspected sources

| Tool | Repository | Commit inspected | Licence (repository file) |
|---|---|---|---|
| Humanizer | https://github.com/blader/humanizer | `a32f244` | MIT |
| Engineering skills (contains `grill-me`) | https://github.com/mattpocock/skills | `abeeaf9` | MIT |
| VoiceStudio | https://github.com/debpalash/VoiceStudio | `f08b69c` | AGPL-3.0-only |

Inspection date: 2026-11-19, shallow clones (`--depth 1`). Instructions below come from each repository's `README.md`. Commands may change; recheck before running.

## Humanizer

Purpose: edit prose so it reads naturally. Not for evading AI detectors. Do not apply it to code, formulas, paths, URLs or dataset field names.

**Claude Code** (documented; requires Claude Code 2.1.142 or newer). Run these INSIDE Claude Code:

```text
/plugin marketplace add blader/humanizer
/plugin install humanizer@humanizer
```

Older Claude Code, run in a TERMINAL: `npx skills add blader/humanizer --global --agent claude-code`. This is global; use it only if the plugin route is not available.

**Claude.ai / Claude Desktop** (documented): download the repository ZIP (Code, Download ZIP) and upload it as a skill in Settings.

Check: in Claude Code, type `/humanizer` and confirm the command is recognised. Verification status: not performed.

Remove or disable: `/plugin` menu in Claude Code (uninstall or disable `humanizer`); in Claude.ai, remove the skill in Settings.

Project-local installation: the README documents a project-only option (`-l`) only for the `pi` agent, not for Claude Code. Whether the Claude Code plugin can be scoped to one project: Desconhecido nos materiais fornecidos.

## Grill Me

Verified name: `grill-me` at `skills/productivity/grill-me/SKILL.md`. It only tells the agent to call the `grilling` skill (`skills/productivity/grilling/SKILL.md`), which runs rounds of numbered questions, each with a recommended answer. `grill-me` has `disable-model-invocation: true`, so it runs only when the user invokes it.

**Claude Code** (documented). Run in a TERMINAL:

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

The README warns to pick one method per agent (plugin or skills.sh), otherwise every skill appears twice. The exact slash command to invoke `grill-me` after installation: Desconhecido nos materiais fornecidos; check the plugin's skill list in Claude Code.

Check: list available skills in Claude Code and confirm `grill-me` and `grilling` appear. Verification status: not performed.

Remove or disable: `claude plugin` management commands or the `/plugin` menu.

Difference to keep in mind: a chat can follow the written instructions of `grilling` without the plugin being installed. That is not an installation.

## VoiceStudio (evaluated, integration pending)

Evidence from the repository: desktop app plus local backend; default engine OmniVoice (k2-fsa); `pt-BR` and `pt-PT` are separate language options; runs on CPU (slower) or GPU; a local server on port 3900 with an OpenAI-compatible HTTP route for transcription (`POST /v1/audio/transcriptions`), WebSocket and MCP.

Limitation of this inspection: no documented endpoint for speech synthesis was found in `docs/speech-platform.md`. This is a limit of what was read, not proof that none exists. Needed evidence: the engine pages under `docs/engines/` and the `backend` routes.

### Licences, kept separate (not a legal assessment)

| Layer | What the sources say | Status |
|---|---|---|
| VoiceStudio application | AGPL-3.0-only. `LICENSE-NOTICE.md`: if you modify it and offer it to others over a network, you must offer the modified source under AGPL-3.0. Embedding in a closed product needs a separate commercial licence. | Verified in file; applicability to this project pending review |
| Engine / model (OmniVoice, OmniVoice-GGUF) | `docs/licensing/model-inventory.md` states that four records, which cite OmniVoice, OmniVoice-GGUF, NLLB and Llama-OuteTTS, are `noncommercial`; and that model-card labels such as MIT or Apache-2.0 remain upstream metadata until weights and components are checked. | Pending verification against the upstream model card |
| Voices | README: clone a voice only with its owner's permission; misuse is prohibited. | Rule recorded; no voice selected |
| Distribution of generated audio and models | Generated output "has its own licences" per README. Terms for redistributing audio in a public repository or presentation: Desconhecido nos materiais fornecidos. | Pending |

No authorisation is assumed from the academic nature of the project. Record the applicable terms before any use.

### Options (proposal only, no decision taken)

| Option | Feasibility | Limitations | Privacy | Licensing | Work |
|---|---|---|---|---|---|
| A. VoiceStudio with verified integration | Unknown until a synthesis interface is verified | CPU slow; model download size unknown; separate environment | Local generation per README; confirm no network calls | AGPL app plus engine terms, see table | Verify interface, install isolated, proof of concept |
| B. Pre-generated audio, with authorised use and distribution | Feasible if terms allow | Static; no dynamic text | No data leaves the device at runtime | Depends on engine and voice terms | Generate once, store outside Git, document terms |
| C. Browser voice (`speechSynthesis`) | Feasible, no install | Quality depends on browser and installed pt-BR voice | Depends on the browser's voice provider; unverified | Browser-provided | Small |

`speechSynthesis` is listed only as a proposed alternative. The decision belongs to the project owner.

## Repository status (for the README)

| Item | Status |
|---|---|
| Humanizer | Inspected; installation pending |
| Grill Me | Inspected; installation pending |
| VoiceStudio | Evaluated; integration pending |
| Dataset catalog | Created; direct links pending verification |
