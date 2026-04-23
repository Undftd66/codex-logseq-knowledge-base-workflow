#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path


H1_RE = re.compile(r"^#\s+(.+?)\s*$")
ALIAS_RE = re.compile(r"^alias::\s*(.+?)\s*$", re.IGNORECASE)


@dataclass
class Hit:
    score: int
    path: Path
    canonical: str
    aliases: list[str]
    heading: str | None
    snippets: list[str]


def stem_to_title(stem: str) -> str:
    return stem.replace("___", "/")


def parse_aliases(lines: list[str]) -> list[str]:
    vals: list[str] = []
    for line in lines:
        m = ALIAS_RE.match(line)
        if not m:
            continue
        vals.extend([x.strip() for x in m.group(1).split(",") if x.strip()])
    return vals


def parse_heading(lines: list[str]) -> str | None:
    for line in lines:
        m = H1_RE.match(line)
        if m:
            return m.group(1).strip()
    return None


def tokenize_query(query: str) -> list[str]:
    return [t for t in re.split(r"\W+", query.lower()) if len(t) >= 2]


def score_file(path: Path, repo: Path, terms: list[str]) -> Hit | None:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    canonical = stem_to_title(path.stem)
    aliases = parse_aliases(lines)
    heading = parse_heading(lines)

    haystacks = [canonical.lower(), *(a.lower() for a in aliases)]
    if heading:
        haystacks.append(heading.lower())

    score = 0
    snippets: list[str] = []

    for term in terms:
        for h in haystacks:
            if term == h:
                score += 25
            elif term in h:
                score += 12

    for line in lines:
        lower = line.lower()
        hits = sum(lower.count(term) for term in terms)
        if hits:
            score += hits
            if len(snippets) < 3:
                snippets.append(line.strip()[:180])

    if score == 0:
        return None

    return Hit(score=score, path=path.relative_to(repo), canonical=canonical, aliases=aliases, heading=heading, snippets=snippets)


def search(repo: Path, query: str) -> tuple[list[Hit], list[Hit]]:
    terms = tokenize_query(query)
    wiki_hits: list[Hit] = []
    raw_hits: list[Hit] = []

    for path in sorted((repo / "pages").rglob("*.md")):
        hit = score_file(path, repo, terms)
        if not hit:
            continue
        if Path(hit.path).parts[:2] == ("pages", "raw"):
            raw_hits.append(hit)
        else:
            wiki_hits.append(hit)

    wiki_hits.sort(key=lambda h: (-h.score, str(h.path)))
    raw_hits.sort(key=lambda h: (-h.score, str(h.path)))
    return wiki_hits, raw_hits


def print_hits(title: str, hits: list[Hit], limit: int) -> None:
    print(title)
    if not hits:
        print("  (none)")
        return
    for hit in hits[:limit]:
        alias_part = f" | aliases: {', '.join(hit.aliases)}" if hit.aliases else ""
        heading_part = f" | heading: {hit.heading}" if hit.heading else ""
        print(f"  - [[{hit.canonical}]] | path: `{hit.path}` | score: {hit.score}{alias_part}{heading_part}")
        for snippet in hit.snippets:
            print(f"      {snippet}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Search a Logseq vault with wiki-first and raw-second grouping.")
    parser.add_argument("--repo", default=".", help="Repo root containing pages/")
    parser.add_argument("--query", required=True, help="Question or search query")
    parser.add_argument("--limit", type=int, default=8, help="Max results per section")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    wiki_hits, raw_hits = search(repo, args.query)
    print(f'Query: "{args.query}"')
    print()
    print_hits("Wiki-first hits", wiki_hits, args.limit)
    print()
    print_hits("Raw fallback hits", raw_hits, args.limit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
