---
name: logseq-linking
description: Write and revise Logseq markdown knowledge pages with correct internal linking and a final reference check. Use when working in Logseq graphs, especially when creating or editing wiki-style articles, notes, or source pages under `pages/`, and when Codex should prefer Logseq page references, aliases, block references, embeds, and properties over plain markdown file links.
---

# Logseq Linking

Use Logseq-native internal links for any target that is another page or block in the graph. Preserve markdown links for external URLs and local binary assets such as PDFs, images, audio, and video.

Read [references/logseq-linking.md](./references/logseq-linking.md) before writing or revising Logseq pages. Use it as the grammar source for page references, aliases, block references, embeds, backlinks, and properties.

## Workflow

### 1. Build or refresh an index before drafting when the topic is non-trivial

- Run:

```bash
python3 ~/.codex/skills/logseq-linking/scripts/build_index.py --repo /absolute/path/to/repo
```

- Use the index to identify:
  - canonical page identities that already exist in the graph
  - aliases that should be reused
  - explicit block ids that can be referenced or embedded
- Prefer a generated index over a manually maintained index. It stays current and avoids drift.

### 1a. Align page identity before writing references

- In Logseq file-based graphs, page identity defaults to the filename-derived page title.
- Do not assume the first markdown heading defines the page identity.
- If the human-readable article title differs from the filename-derived page title, do one of these before writing `[[Human Title]]` references:
  - rename the file so the page identity matches the intended title
  - add `alias:: Human Title` in the first block of the page
- Treat this as a hard rule. A heading without a matching filename or alias can cause references to open empty pages.

### 2. Choose the right Logseq link form for the granularity of the reference

- Use `[[Page Name]]` for a normal page-level concept link.
- Use `[label]([[Page Name]])` when the prose needs a different visible label.
- Use `((block-id))` when pointing to a specific section, example, definition, or granular claim within another page.
- Use `{{embed [[Page Name]]}}` when the whole page content should be transcluded.
- Use `{{embed ((block-id))}}` when only a specific block should be transcluded.
- Prefer ordinary page references over embeds unless the task explicitly benefits from transclusion.
- Use properties only where they add graph value; keep page-level properties in the first block of the page.

### 3. Apply repo conventions

- Apply this skill to any Logseq graph content under `pages/`.
- Prefer Logseq page references for internal knowledge links between graph pages regardless of which topic directory they live in.
- Keep markdown links for external documentation and for local non-page assets such as `.pdf`, image, audio, or video files.
- Do not use relative markdown links to another Logseq page when a page reference will do the job, because markdown file links do not create backlinks in the graph.
- Prefer linking the first substantial mention of an existing concept page in an article. Link later mentions only when it improves navigation.

### 4. Run the ref check before finishing

- Run:

```bash
python3 ~/.codex/skills/logseq-linking/scripts/ref_check.py --repo /absolute/path/to/repo path/to/file.md
```

- Accept the checker as authoritative for:
  - broken `[[Page]]` references
  - broken `((block-id))` references
  - heading-to-page-identity mismatches without aliases
  - local `.md` links that should be page references
  - likely unlinked mentions when suggestion mode is enabled
- For mention suggestions on a focused writing area, run:

```bash
python3 ~/.codex/skills/logseq-linking/scripts/ref_check.py --repo /absolute/path/to/repo --suggest-mentions --suggest-scope pages/topic-dir path/to/file.md
```

- Fix broken refs and convert markdown page links before considering the edit done.

## Output expectations

- Leave article prose and note structure to the task.
- Ensure internal graph navigation is explicit and valid.
- Prefer a smaller number of accurate links over dense over-linking.
- Keep link targets canonical and reusable across the graph.

## Resources

- Syntax and repo rules: [references/logseq-linking.md](./references/logseq-linking.md)
- Graph indexer: [scripts/build_index.py](./scripts/build_index.py)
- Ref checker: [scripts/ref_check.py](./scripts/ref_check.py)
