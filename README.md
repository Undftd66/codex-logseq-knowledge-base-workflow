# Codex Logseq Knowledge Base Workflow

This repository packages reusable Codex instructions and skills for building a Logseq-based knowledge workflow.

The workflow is local-first and source-backed:

1. Capture credible sources into a durable raw layer.
2. Turn sources into human-readable, bidirectionally linked Logseq wiki pages.
3. Synthesize stable wiki pages into survey articles.
4. Answer vault questions from local wiki pages first, raw notes second, and external sources only as fallback.

## Repository Layout

```text
.
├── AGENTS.md
├── agents/
│   ├── logseq-vault/AGENTS.md
│   ├── pages/AGENTS.md
│   └── raw/AGENTS.md
├── docs/
│   └── knowledge-pipeline.md
└── skills/
    ├── logseq-linking/
    ├── logseq-source-snapshot/
    ├── logseq-survey-synthesis/
    ├── logseq-vault-qa/
    └── logseq-wiki-synthesis/
```

## Core Ideas

### Source Snapshot

Capture authoritative material before writing synthesis. A raw source layer should contain more than links: local PDFs when useful, source metadata, checked dates, official-doc snapshots, and staleness-check anchors.

Skill: `logseq-source-snapshot`

### Wiki Synthesis

Turn raw sources into reusable concept pages. Pages should be readable, source-backed, graph-native, and structured with useful headers for human attention and future block references.

Skill: `logseq-wiki-synthesis`

### Survey Synthesis

Write survey pages only after concept pages exist. Surveys should explain relationships among concepts, use denser links than normal wiki pages, and cite local raw sources inline near the claims they support.

Skill: `logseq-survey-synthesis`

### Logseq Linking

Use Logseq-native page refs, aliases, block refs, and embeds correctly. Do not assume an H1 heading defines page identity; in file-backed Logseq graphs, filename-derived identity matters unless an alias is declared.

Skill: `logseq-linking`

### Vault QA

Answer questions from the vault before going outward. Search local wiki pages first, raw notes second, and use external sources only when the vault is insufficient, contradictory, or time-sensitive.

Skill: `logseq-vault-qa`

## Install Skills

Clone this repo, then copy the skills into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/logseq-* ~/.codex/skills/
```

Restart Codex or start a new session so the skills are discoverable.

## Install AGENTS Policies

Copy the vault-wide policy to a Logseq vault root:

```bash
cp AGENTS.md /path/to/logseq-vault/AGENTS.md
```

Optional subtree policies:

```bash
cp agents/pages/AGENTS.md /path/to/logseq-vault/pages/AGENTS.md
mkdir -p /path/to/logseq-vault/pages/raw
cp agents/raw/AGENTS.md /path/to/logseq-vault/pages/raw/AGENTS.md
```

Use nested `AGENTS.md` files only when a subtree genuinely needs stricter rules.

## Optional Vault Query Command

The `logseq-vault-qa` skill includes a reusable search script:

```bash
python3 ~/.codex/skills/logseq-vault-qa/scripts/search_vault.py \
  --repo /path/to/logseq-vault \
  --query "what is subagent"
```

For convenience, add this wrapper inside a vault as `scripts/query-kb`:

```bash
#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [ "$#" -lt 1 ]; then
  echo "Usage: ./scripts/query-kb \"your question\"" >&2
  exit 1
fi

python3 "$HOME/.codex/skills/logseq-vault-qa/scripts/search_vault.py" \
  --repo "$ROOT_DIR" \
  --query "$*"
```

Then run:

```bash
./scripts/query-kb "your question"
```

## Validate Skills

If you have the system `skill-creator` skill installed, validate each skill:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/logseq-linking
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/logseq-source-snapshot
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/logseq-survey-synthesis
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/logseq-vault-qa
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/logseq-wiki-synthesis
```

## Typical Usage

### Start a New Topic

```text
Use $logseq-source-snapshot to collect authoritative sources for <topic>.
```

### Write Concept Pages

```text
Use $logseq-wiki-synthesis to create Logseq wiki pages from the captured sources.
```

### Check Links

```bash
python3 ~/.codex/skills/logseq-linking/scripts/ref_check.py \
  --repo /path/to/logseq-vault \
  pages
```

### Write a Survey

```text
Use $logseq-survey-synthesis to synthesize these concept pages into a survey article with inline local source citations.
```

### Ask the Vault a Question

```text
Use $logseq-vault-qa to answer this question from the vault first: <question>
```

Or use the wrapper:

```bash
./scripts/query-kb "<question>"
```

## Mistakes This Workflow Prevents

- Treating a list of links as a durable source base.
- Writing wiki pages before capturing raw sources.
- Mixing raw notes, concept pages, and survey pages into one artifact.
- Using markdown file links instead of Logseq page refs for internal graph links.
- Assuming an H1 heading defines Logseq page identity.
- Letting long wiki pages become unstructured walls of text.
- Jumping to the web before checking the local vault.

## Portability Notes

Before publishing or sharing this repo:

```bash
rg "/Users/|Documents/logseq|runzhoucao" .
```

Replace machine-specific paths with portable placeholders such as:

```text
~/.codex/skills
/path/to/logseq-vault
```

Do not publish private vault content, private source snapshots, or sensitive internal notes unless intended.

## License

See [LICENSE](./LICENSE).
