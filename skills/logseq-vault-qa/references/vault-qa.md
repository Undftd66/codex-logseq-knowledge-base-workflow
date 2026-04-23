# Vault QA reference

This skill defines how to answer questions in a Logseq vault without treating the open web as the default retrieval layer.

## Retrieval order

Use this precedence:

1. local wiki-like pages under `pages/` except `pages/raw/`
2. local raw notes and local files under `pages/raw/`
3. external sources only when needed

## What counts as ambiguous

A question is ambiguous or unresolved when:

- no local page answers it directly
- multiple local pages disagree
- the local page gives a framing but not enough detail
- the answer requires evidence that only exists in the raw layer
- the answer is clearly time-sensitive and the vault does not preserve currentness

## Answer style

- Answer from the local layer first when possible.
- Cite local page refs inline or nearby when practical.
- If the answer required external fallback, say so explicitly.

## Update rule

If external fallback materially improves the vault’s understanding, suggest a local update or make one if the user asks.
