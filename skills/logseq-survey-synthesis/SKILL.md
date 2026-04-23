---
name: logseq-survey-synthesis
description: Write survey-style Logseq articles that synthesize multiple existing wiki pages into one higher-level narrative. Use after concept pages already exist and when Codex should produce an overview, comparison, or map of a topic while linking back to the underlying wiki pages instead of replacing them.
---

# Logseq Survey Synthesis

Turn a set of stable concept pages into a higher-level survey. Treat this as the synthesis and overview stage, not the source-capture or concept-definition stage.

Read [references/survey-synthesis.md](./references/survey-synthesis.md) before drafting.

Use [$logseq-linking](../logseq-linking/SKILL.md) whenever you create or revise survey pages.

## Workflow

### 1. Start from stable wiki pages

- Select the existing concept pages that belong in the survey.
- Re-read them before writing the survey.
- Return to the raw layer only when the survey needs to resolve a conflict or sharpen an important claim.

### 2. Define the survey question

- Decide what the survey is trying to help the reader grasp:
  - conceptual map
  - comparison of approaches
  - stack decomposition
  - tradeoff landscape
  - historical progression
- Use that question to choose section boundaries.

### 3. Preserve the page hierarchy

- Let concept pages remain the canonical place for local detail.
- Let the survey page explain relationships among those pages.
- Use page refs throughout so the survey strengthens the graph instead of duplicating it.
- Use block refs or embeds when a precise local definition, taxonomy, or quote should stay close to the survey claim that depends on it.
- Favor denser graph wiring in surveys than in concept pages. A survey is allowed to be more referential if that reduces navigation cost for the reader.
- Use inline local citations to raw source pages as the default citation style for surveys.

### 4. Write synthesis, not concatenation

- Compare, group, contrast, and connect.
- Do not simply restate each page in sequence.
- The survey should reduce navigation cost while still sending the reader back to the underlying pages when needed.

### 5. Keep concepts and statements close together

- For each major survey claim, keep the nearest supporting concept links in the same block or immediately adjacent block.
- When a local definition matters to comprehension, prefer a nearby block ref or block embed over forcing the reader to jump away immediately.
- Use a page embed only when the full page is short and genuinely belongs inline.
- Prefer inline raw-source citations in one of these forms:
  - a sentence-level citation at the end of the sentence, e.g. `... improved parallelization ([[Attention Is All You Need]])`
  - a paragraph-level citation sentence, e.g. `This comparison draws mainly on [[Attention Is All You Need]] and [[Language Models are Few-Shot Learners]].`
- Default pattern:
  - section heading
  - synthetic claim paragraph
  - nearby inline local citations, `See also` refs, or a selective block embed
  - continuation or comparison paragraph

### 6. Accept longer surveys when wiring improves comprehension

- Survey pages can be longer than concept pages if the extra length comes from better connection rather than redundancy.
- A longer survey is justified when it:
  - reduces conceptual jumping
  - compares multiple ideas directly
  - keeps support close to interpretation
  - makes reading order clearer

### 7. Close with navigation value

- End with linked next-reading paths, comparisons, or open questions if helpful.
- Keep the survey readable as a standalone page while preserving backlinks to the concept pages.

## Mistakes to avoid

- Do not write the survey before the concept pages exist.
- Do not duplicate the full content of every concept page.
- Do not flatten distinct ideas into one vague summary.
- Do not push all references to the end of the survey page.
- Do not make the reader constantly leave the survey just to recover a local definition.
- Do not let the survey become a presentation page unless that is the explicit task.

## Resources

- Survey-writing guidance: [references/survey-synthesis.md](./references/survey-synthesis.md)
- Linking and ref checks: [$logseq-linking](../logseq-linking/SKILL.md)
