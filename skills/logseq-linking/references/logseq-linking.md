# Logseq linking reference

This reference summarizes the Logseq docs that matter for article writing, link choice, and reference checks.

## Why linking matters

Logseq pages are collections of blocks, and linking to a page creates a bidirectional relationship automatically. A written page link creates a corresponding backlink in the target page's linked references section. Plain text mentions without page references appear as unlinked references instead.

Use page references when the target is another concept or note in the graph and backlink creation matters.

## Internal link grammar

Use these forms:

- Page reference: `[[Page Name]]`
- Block reference: `((block-id))`
- Page alias link: `[label]([[Page Name]])`
- External link: `[label](https://example.com)`

Use a page alias property in the first block of a page when one shorthand should resolve to a canonical page:

```text
alias:: PKM
```

## Page identity versus heading

In a file-backed Logseq graph, the page identity is derived from the filename unless an alias is used for alternate lookup. The first markdown heading is content, not a guaranteed page identifier.

That means a file such as `tokens.md` with a heading `# Tokens and Tokenization` should not be referenced as `[[Tokens and Tokenization]]` unless one of these is true:

- the file has been renamed so its page identity matches that title
- the page declares `alias:: Tokens and Tokenization`

Treat mismatched filename and heading as a graph-navigation risk. If the intended visible title differs from the filename-derived identity, add an alias in the first block before creating links.

## Embeds

Use embeds only when the task needs transclusion rather than navigation.

- Page embed: `{{embed [[Page Name]]}}`
- Block embed: `{{embed ((block-id))}}`

Edits to embedded content affect the original content. Embedding does not replace ordinary page references for concept linking inside articles.

## Link-choice rules

Choose the narrowest form that matches the need:

- Use a page reference when the target concept is the whole page.
- Use a block reference when the target is a specific section, example, quote, or claim inside a page.
- Use a page embed when the reader should see the full target page inline.
- Use a block embed when the reader should see one specific block inline.

Prefer references over embeds unless the task explicitly benefits from transclusion, because embeds are heavier and change the reading flow.

## Backlinks and references

Backlinks are created automatically by page and block references. Do not create reciprocal edits just to simulate a backlink; use the correct reference syntax and let Logseq build the reverse view.

Unlinked references are useful as a signal that an existing page is being mentioned without a proper page reference. Treat that as a prompt to consider adding `[[Page Name]]` or an alias link when the mention is conceptually important.

## Properties

Properties use `name:: value` syntax.

- Put page properties in the first block of a page.
- Put block properties in the block they annotate.
- Property values can include page references and tags.

Useful page-level properties include `title::`, `alias::`, and `tags::` when they genuinely improve graph navigation.

## Indexing guidance

Before drafting or revising a non-trivial page, generate an index of existing pages, aliases, and block ids from the graph. A generated index is preferable to a manually curated one because it reflects the current graph without manual maintenance.

The index is most useful for:

- reusing canonical page titles
- finding existing aliases before inventing new labels
- locating explicit block ids when only part of a page should be referenced or embedded
- spotting near-duplicate pages before writing
- spotting pages whose heading differs from filename-derived identity

## Generic graph conventions

- Treat any `.md` file under `pages/` as a graph page candidate.
- Prefer Logseq page references for internal links between graph pages.
- Keep markdown links for:
  - external websites
  - local PDFs
  - images, audio, or video assets
- Prefer linking canonical page titles that already exist in the graph instead of creating near-duplicate wording.

## Ref-check policy

Before finishing a page revision:

1. Check whether every `[[Page]]` target resolves to an existing page or alias.
2. Check whether every `((block-id))` target resolves to an indexed block id.
3. Check whether the page heading differs from the filename-derived page identity without a corresponding alias.
4. Check whether any local markdown file link points at another graph page and convert it to a page reference when appropriate.
5. Optionally check for likely unlinked mentions inside a chosen scope.
6. Keep the page readable; do not link every repeated mention.

## Doc sources

- Contents: https://docs.logseq.com/#/page/contents
- Why linking matters: https://docs.logseq.com/#/page/why%20linking%20matters
- Aliases and external links: https://docs.logseq.com/#/page/aliases%20and%20external%20links
- Backlink: https://docs.logseq.com/#/page/term%2Fbacklink
- Page and block references: https://docs.logseq.com/#/page/page%20and%20block%20references
- Page embed: https://docs.logseq.com/#/page/page%20embed
- Block embed: https://docs.logseq.com/#/page/block%20embed
- Properties: https://docs.logseq.com/#/page/properties
