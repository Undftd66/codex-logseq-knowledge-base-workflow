#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
from dataclasses import dataclass, asdict, field
from pathlib import Path


H1_RE = re.compile(r"^#\s+(.+?)\s*$")
TITLE_PROP_RE = re.compile(r"^title::\s*(.+?)\s*$", re.IGNORECASE)
ALIAS_PROP_RE = re.compile(r"^alias::\s*(.+?)\s*$", re.IGNORECASE)
ID_PROP_RE = re.compile(r"^\s*id::\s*([0-9a-fA-F-]{36})\s*$")
HEADING_RE = re.compile(r"^(#+)\s+(.+?)\s*$")
PROPERTY_RE = re.compile(r"^\s*[A-Za-z0-9_.!*+\-_\?$%&=<>]+\s*::")


@dataclass
class BlockInfo:
    id: str
    page: str
    path: str
    heading: str | None = None
    preview: str | None = None


@dataclass
class PageInfo:
    canonical_title: str
    path: str
    aliases: list[str] = field(default_factory=list)
    heading: str | None = None


def stem_to_title(stem: str) -> str:
    return stem.replace("___", "/")


def parse_aliases(raw: str) -> list[str]:
    return [p.strip() for p in raw.split(",") if p.strip()]


def extract_page_and_blocks(path: Path, repo: Path) -> tuple[PageInfo, list[BlockInfo]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    canonical_title = stem_to_title(path.stem)
    heading: str | None = None
    aliases: list[str] = []
    for line in lines:
        if m := H1_RE.match(line):
            heading = m.group(1).strip()
            break
    for line in lines:
        if m := ALIAS_PROP_RE.match(line):
            aliases.extend(parse_aliases(m.group(1)))

    page = PageInfo(
        canonical_title=canonical_title,
        path=str(path.relative_to(repo)),
        aliases=sorted(set(aliases)),
        heading=heading,
    )

    blocks: list[BlockInfo] = []
    current_heading: str | None = None
    last_content: str | None = None
    for line in lines:
        if m := HEADING_RE.match(line):
            current_heading = m.group(2).strip()
        stripped = line.strip()
        if stripped and not PROPERTY_RE.match(stripped):
            if not stripped.startswith("```"):
                last_content = stripped[:160]
        if m := ID_PROP_RE.match(line):
            blocks.append(
                BlockInfo(
                    id=m.group(1),
                    page=canonical_title,
                    path=str(path.relative_to(repo)),
                    heading=current_heading,
                    preview=last_content,
                )
            )

    return page, blocks


def render_markdown(pages: list[PageInfo], blocks: list[BlockInfo]) -> str:
    out: list[str] = []
    out.append("# Graph Index")
    out.append("")
    out.append("## Pages")
    for page in pages:
        alias_part = f" | aliases: {', '.join(page.aliases)}" if page.aliases else ""
        heading_part = f" | heading: {page.heading}" if page.heading else ""
        out.append(f"- [[{page.canonical_title}]] | path: `{page.path}`{alias_part}{heading_part}")
    out.append("")
    out.append("## Blocks")
    for block in blocks:
        heading_part = f" | heading: {block.heading}" if block.heading else ""
        preview_part = f" | preview: {block.preview}" if block.preview else ""
        out.append(f"- (({block.id})) | page: [[{block.page}]] | path: `{block.path}`{heading_part}{preview_part}")
    out.append("")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build an index of Logseq pages, aliases, and explicit block ids.")
    parser.add_argument("--repo", default=".", help="Repo root containing pages/")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--write", help="Optional file path to write the index to")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    pages_dir = repo / "pages"
    pages: list[PageInfo] = []
    blocks: list[BlockInfo] = []

    for md in sorted(pages_dir.rglob("*.md")):
        page, page_blocks = extract_page_and_blocks(md, repo)
        pages.append(page)
        blocks.extend(page_blocks)

    if args.format == "json":
        payload = {
            "pages": [asdict(p) for p in pages],
            "blocks": [asdict(b) for b in blocks],
        }
        output = json.dumps(payload, indent=2, ensure_ascii=False)
    else:
        output = render_markdown(pages, blocks)

    if args.write:
        target = Path(args.write)
        if not target.is_absolute():
            target = repo / target
        target.write_text(output, encoding="utf-8")
    else:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
