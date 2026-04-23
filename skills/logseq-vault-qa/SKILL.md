---
name: logseq-vault-qa
description: Answer questions inside a Logseq vault with a local-first retrieval policy. Use when the user asks about material that may already exist in the vault and Codex should search local wiki pages first, local raw notes and files second, and external sources only when the vault is insufficient, contradictory, or explicitly time-sensitive.
---

# Logseq Vault QA

Answer from the vault before going outward.

Read [references/vault-qa.md](./references/vault-qa.md) before answering vault questions.

Use [$logseq-linking](../logseq-linking/SKILL.md) when the task turns into updating or creating Logseq pages.

## Workflow

### 1. Search the local wiki layer first

- Run:

```bash
python3 ~/.codex/skills/logseq-vault-qa/scripts/search_vault.py --repo /absolute/path/to/repo --query "user question"
```

- In this repo, prefer the wrapper command:

```bash
./scripts/query-kb "user question"
```

- Treat non-raw pages under `pages/` as the first answer layer.
- Prefer existing concept pages, workflow pages, and topic pages over raw material when they already settle the question.

### 2. Judge sufficiency before escalating

The local wiki layer is insufficient when one or more of these are true:

- no relevant page appears
- the relevant page only mentions the topic but does not answer it
- multiple local pages disagree materially
- the answer needs direct evidence from captured raw notes or local files
- the question depends on currentness that the vault does not preserve

### 3. Search the raw layer second

- If the wiki layer is insufficient, search `pages/raw/` and local files next.
- Prefer raw notes, snapshots, and local PDFs when the question is evidentiary or mechanism-heavy.
- Use local raw pages as the supporting citation layer even when the answer is phrased in your own words.

### 4. Use external resources only as fallback

- Go outward only if local wiki and raw do not settle the question, or if the user explicitly asks for current or latest information.
- If you use external sources, say that you did.
- Distinguish clearly between:
  - what was already in the vault
  - what required external confirmation

### 5. Answer with local citations when possible

- Cite local page refs in the answer whenever the vault supports the answer.
- Prefer the nearest relevant page refs instead of only a general source list.
- If the answer is primarily sourced from raw notes, cite the raw pages directly.

## Mistakes to avoid

- Do not jump to the web before checking the local wiki.
- Do not skip the raw layer when the wiki page is incomplete.
- Do not answer from vague memory of the vault without actually searching it.
- Do not hide external fallback when it was required.

## Resources

- Vault QA guidance: [references/vault-qa.md](./references/vault-qa.md)
- Local-first search: [scripts/search_vault.py](./scripts/search_vault.py)
