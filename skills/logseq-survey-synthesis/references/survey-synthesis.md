# Survey synthesis reference

This stage produces the overview layer of the knowledge system.

## Purpose

Survey pages should help a reader grasp relationships across multiple concept pages more quickly than opening each one separately.

## Good survey moves

- define a central question
- group related concepts
- compare mechanisms
- separate architecture from workflow from evaluation
- name tradeoffs explicitly
- point back to concept pages
- keep claim and support close together
- use denser page refs than a normal concept page when that improves navigation
- use selective block refs or embeds for definitions and anchor statements
- use inline local citations to raw source pages

## Wiring rule

Survey pages should usually wire more aggressively than concept pages.

- A concept page can often end with a compact related-articles section.
- A survey page should more often place supporting refs near the claim they support.
- If a section depends on a precise definition that already exists elsewhere, use a block ref or block embed near that section instead of forcing the reader to jump away immediately.

The survey should still synthesize rather than copy. The point of denser wiring is to reduce navigation cost, not to duplicate whole pages.

## Citation rule

Prefer local raw-source citations inline rather than isolating all source support at the bottom of the page.

Good default forms are:

- sentence-level citation:
  - `The Transformer improved training parallelism ([[Attention Is All You Need]]).`
- paragraph-level citation sentence:
  - `This section draws mainly on [[Attention Is All You Need]] and [[Language Models are Few-Shot Learners]].`

Use concept-page refs and raw-source refs together when useful:

- concept page for navigation
- raw-source page for evidence

This keeps the survey readable while still making the evidentiary basis visible in place.

## Embed rule

Use embeds selectively.

- Use a block embed when one existing block is especially clarifying and should remain verbatim.
- Use a page embed only when the embedded page is short and genuinely belongs inline.
- Prefer page refs over embeds when a simple pointer is enough.

## Block pattern

A good survey section often looks like this:

1. section header
2. synthesis paragraph
3. nearby refs or a selective embed
4. comparison or implication paragraph

This keeps the reader oriented while preserving the relationship between the survey and the underlying concept pages.

## Bad survey moves

- repeating each source page in sequence
- replacing the concept pages instead of linking to them
- importing raw-source detail that belongs in stage 1 or stage 2
- isolating the supporting refs at the end instead of near the claim
- embedding too much and turning the survey into a copy of the concept pages
- mixing overview writing with presentation writing unless explicitly requested
