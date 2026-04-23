alias:: Knowledge Pipeline, Idea Exploration Workflow

# Knowledge Pipeline

## Model

The workflow we have been converging on is a three-stage pipeline. First, capture authoritative material and persist it locally. Second, turn that material into readable, bidirectionally linked wiki pages. Third, write a survey article that helps a reader grasp the landscape across multiple wiki pages. The stages should not be collapsed into one step, because each stage solves a different problem.

## Stage 1: Source Snapshot

The first stage is evidence capture. A designated topic is chosen, high-quality sources are collected, and they are persisted under the raw layer with enough metadata to survive later re-reading. This means more than a link list. It means local PDFs when useful, snapshot-style notes for official web docs, source credibility fields, and staleness-check metadata. The output of stage 1 is not explanation. It is an evidence base.

Use the skill `logseq-source-snapshot` for this stage.

## Stage 2: Wiki Synthesis

The second stage is explanation. Raw material is turned into human-readable concept pages that explain one mechanism, pattern, or topic at a time. These pages should be graph-native, source-backed, and structured for reading. They should not be presentation pages, and they should not assume the reader will inspect the raw notes first. The output of stage 2 is a reusable knowledge layer.

Use the skills `logseq-wiki-synthesis` and `logseq-linking` for this stage.

## Stage 3: Survey Synthesis

The third stage is overview. Multiple wiki pages are read together and synthesized into a survey article that maps the territory, compares related ideas, and reduces navigation cost. A survey page should help the reader grasp the structure of a topic more quickly than opening every concept page from scratch. It should link back to the concept pages rather than replace them.

Unlike a concept page, a survey page usually benefits from denser wiring. Claims should stay close to the concept pages they depend on. When a local definition or precise statement already exists elsewhere, a nearby block reference or selective embed can reduce the need for context-switching. The goal is not to copy all underlying pages into the survey. The goal is to keep explanation and support close enough that the reader can stay oriented while moving across multiple ideas.

This means survey pages are often allowed to be longer than concept pages, provided that the extra length comes from connection rather than repetition. A good survey section usually has a section header, a synthesis paragraph, nearby references or a carefully chosen embed, and then a comparison or implication paragraph. Inline citations to local raw-source pages are the preferred source style in this stage, because they keep evidence close to the sentence or paragraph that depends on it. That structure keeps the survey readable while also making the graph more navigable.

Use the skills `logseq-survey-synthesis` and `logseq-linking` for this stage.

## Mistakes We Made

The first recurring mistake was mixing stages. We initially used wiki pages and defense pages too interchangeably, which blurred the difference between reusable knowledge and presentation-oriented synthesis. The second mistake was treating links as if they were enough for the raw layer. For official docs and key papers, links alone were not durable enough. We needed snapshots, local files, and staleness metadata. The third mistake was assuming that a markdown heading defined page identity in Logseq. In this file-backed graph, filename-derived identity matters, and human-readable references require aliases when the filename and title diverge. The fourth mistake was writing internal graph links as local markdown file links, which prevented proper backlinks. The fifth mistake was leaving long pages under-structured, which made them harder to read and less useful for later block references.

## Gates Between Stages

Stage 1 is done when the source pack is locally durable and sufficient to support the intended concept pages. Stage 2 is done when the concept pages are readable, graph-linked, and source-backed. Stage 3 is done when the survey page clarifies the relationships among concept pages without flattening them into one vague summary. Each stage should pass its own quality gate before the next begins.

## Working Rule

The best concise way to think about this model is source, then concept, then synthesis. First catch the evidence. Then explain the parts. Then summarize the landscape.
