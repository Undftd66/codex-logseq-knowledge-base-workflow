# Source snapshot reference

Use this stage to build the durable evidence base for a topic.

## Raw-note minimum fields

For each source note under `pages/raw`, prefer capturing:

- title
- source / publisher
- canonical URL
- local file path if present
- source type
- checked date or observed update metadata
- why this source matters
- structured snapshot or digest
- short anchor excerpts
- back references after wiki pages exist

## Source quality order

Prefer sources in roughly this order:

1. original paper or specification
2. official product or vendor documentation
3. internal primary artifact
4. strong empirical evaluation
5. secondary explanation

## Snapshot rules for web docs

When a source is a live web page, store enough metadata to revisit it later:

- canonical URL
- observed title
- observed update metadata if visible
- checked date
- structured snapshot of the current content
- short quoted anchors for later comparison

## Local persistence rules

- Save PDFs locally for core papers when possible.
- Keep markdown links for local PDFs and external URLs.
- Do not assume a URL alone is durable enough for later synthesis.

## Handoff rule

Do not start stage 2 until the raw pack is sufficient to support the intended wiki pages without redoing basic source discovery.
