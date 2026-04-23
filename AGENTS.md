# Logseq Vault Policy

## Scope
Applies to the entire vault unless a deeper `AGENTS.md` overrides it.
This repository is a Logseq knowledge base, not a software project.

## Defaults
- Focus on note quality, structure, and link integrity.
- Do not introduce coding workflows, state-tracking files, or mandatory planning docs unless the user explicitly asks for them.
- Keep reusable workflow logic in external skills or personal tooling, not in this vault.
- Prefer small edits that preserve page intent, links, and history.
- When a subtree has its own `AGENTS.md`, follow the closer file.

## Question Answering Policy
- When questions are asked about this vault, use the local vault as the default source of truth.
- Search local wiki-like pages under `pages/` first, excluding `pages/raw/` unless needed.
- If the local wiki layer is incomplete, ambiguous, contradictory, or too shallow to answer confidently, search `pages/raw/` and local attachments next.
- Explicit local query command for this repo:
  - `./scripts/query-kb "your question"`
- Only use external resources when:
  - the vault does not answer the question
  - local pages disagree materially
  - the question depends on current or latest information
  - the user explicitly asks for outside verification
- Prefer citing local page references in answers when the answer comes from the vault.
- If external information materially changes the local understanding, suggest or perform a local update when appropriate.

## Folder Meanings
- `pages/`: general page space, including reusable wiki pages and other long-form notes
- `pages/raw/`: source captures, transcripts, and evidence notes
- `journals/`: daily notes
- `assets/`: attachments and supporting files

## Non-Goals
- No `PROJECT_STATE.yaml`, `IDEAS.md`, `BLOCKERS.md`, sprint tracking, or Superpowers process scaffolding by default.
