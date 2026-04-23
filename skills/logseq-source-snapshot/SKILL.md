---
name: logseq-source-snapshot
description: Capture authoritative topic sources into a Logseq graph as durable raw notes and local files. Use when starting a new topic, collecting papers, official docs, or external references for later wiki writing, and when Codex should persist source metadata, local copies, snapshot content, and staleness-check fields under `pages/raw`.
---

# Logseq Source Snapshot

Create the raw layer before writing wiki prose. Treat this as the evidence-ingestion stage.

Read [references/source-snapshot.md](./references/source-snapshot.md) before capturing sources.

## Workflow

### 1. Define the topic and evidence boundary

- Name the designated topic clearly.
- Decide which source classes count as admissible evidence for this pass:
  - primary papers
  - official product or vendor docs
  - internal artifacts
  - empirical evaluations
- Prefer a smaller number of high-quality sources over a large pile of weak ones.

### 2. Prefer primary and official sources

- Start with the highest-credibility source available.
- Use official docs for product behavior and operational details.
- Use original papers for mechanism and architecture claims.
- Use secondary summaries only when they add navigational value and do not replace the primary source.

### 3. Persist sources locally

- Create or update one raw note per source under `pages/raw`.
- Save local PDFs for papers when available and useful.
- For official web docs, create a snapshot-style raw note with:
  - canonical URL
  - checked date
  - observed page metadata
  - structured snapshot
  - anchor excerpts for future staleness checks
- If a full local copy is not appropriate, store a durable structured snapshot instead of a bare link.

### 4. Keep raw notes evidentiary

- Separate source capture from interpretation.
- Record what the source says, what type of source it is, and why it is credible.
- Add back references only after the source note itself is stable.
- Update `pages/raw/index.md` so the source pack is discoverable.

### 5. Hand off only when the raw layer is stable

- The raw layer is ready when:
  - every important claim in the planned wiki can be traced to a captured source
  - fragile web docs have snapshot metadata
  - key papers have local PDFs
  - the raw notes are locally readable without reopening the web immediately

## Mistakes to avoid

- Do not treat a list of links as a raw corpus.
- Do not write wiki pages first and try to retrofit source capture later.
- Do not rely on headings or memory when a checked snapshot is needed.
- Do not mix interpretation-heavy wiki prose into raw notes.
- Do not skip local persistence for core papers and then call the source base stable.

## Resources

- Source-capture guidance: [references/source-snapshot.md](./references/source-snapshot.md)
