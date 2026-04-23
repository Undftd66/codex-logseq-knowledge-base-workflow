---
name: logseq-wiki-synthesis
description: Write and revise human-readable, source-backed Logseq wiki pages from captured raw sources. Use after the raw layer exists for a topic and when Codex should produce concept pages, mechanism pages, or explanatory notes with bidirectional links, stable page identity, readable section hierarchy, and explicit source back references.
---

# Logseq Wiki Synthesis

Turn captured sources into readable concept pages. Treat this as the explanation stage rather than the source-capture or survey stage.

Read [references/wiki-synthesis.md](./references/wiki-synthesis.md) before drafting.

Use [$logseq-linking](../logseq-linking/SKILL.md) whenever you create or revise wiki pages.

## Workflow

### 1. Read the raw layer first

- Read the raw notes and, where necessary, the underlying local PDFs or captured source text.
- Do not synthesize from prior digests alone when the underlying source is available locally.
- Decide whether the designated topic should be one page or several linked pages.

### 2. Choose page granularity deliberately

- Prefer one concept, mechanism, or pattern per page.
- Split pages when one page would otherwise mix:
  - architecture and operational limits
  - mechanism and workflow
  - definition and survey
- Keep survey writing separate from concept-page writing.

### 3. Build graph context before drafting

- Run the graph index when the topic is non-trivial.
- Reuse existing page identities and aliases rather than inventing near-duplicates.
- Align page identity before linking:
  - filename-derived page identity is canonical unless alias is declared
  - if the visible title differs, add `alias::` before using that human-readable page ref

### 4. Write for humans first, then for graph structure

- Use prose-first explanation.
- Add section headers when they improve reading flow, reduce cognitive load, or create useful future block boundaries.
- Prefer a shallow, meaningful hierarchy over too many tiny sections.
- End with related articles and sources when that improves navigation.

### 5. Link natively in Logseq

- Use page refs for concept links.
- Use block refs or embeds only when part of another page is the right unit.
- Keep markdown links for external URLs and local non-page assets.
- Run the ref checker before finishing the page.

## Mistakes to avoid

- Do not mix defense framing or presentation framing into wiki pages.
- Do not use local markdown links to other graph pages.
- Do not assume the H1 heading is the page identity.
- Do not write long unstructured walls of text when section headers would improve comprehension.
- Do not create survey pages before the concept pages stabilize.

## Resources

- Wiki-writing guidance: [references/wiki-synthesis.md](./references/wiki-synthesis.md)
- Linking and ref checks: [$logseq-linking](../logseq-linking/SKILL.md)
