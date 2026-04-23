#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path


PAGE_REF_RE = re.compile(r"\[\[([^\[\]]+?)\]\]")
BLOCK_REF_RE = re.compile(r"\(\(([0-9a-fA-F-]{36})\)\)")
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
H1_RE = re.compile(r"^#\s+(.+?)\s*$")
TITLE_PROP_RE = re.compile(r"^title::\s*(.+?)\s*$", re.IGNORECASE)
ALIAS_PROP_RE = re.compile(r"^alias::\s*(.+?)\s*$", re.IGNORECASE)
ID_PROP_RE = re.compile(r"^\s*id::\s*([0-9a-fA-F-]{36})\s*$", re.IGNORECASE)
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]+`")


@dataclass
class PageInfo:
    path: Path
    canonical_title: str
    aliases: set[str] = field(default_factory=set)
    block_ids: set[str] = field(default_factory=set)
    heading: str | None = None


def stem_to_title(stem: str) -> str:
    return stem.replace("___", "/")


def parse_aliases(raw: str) -> set[str]:
    parts = [p.strip() for p in raw.split(",")]
    return {p for p in parts if p}


def extract_page_info(path: Path) -> PageInfo:
    text = path.read_text(encoding="utf-8", errors="replace")
    canonical = stem_to_title(path.stem)
    aliases: set[str] = set()
    block_ids: set[str] = set()
    heading: str | None = None
    for line in text.splitlines():
        if m := H1_RE.match(line):
            heading = m.group(1).strip()
            break
    for line in text.splitlines():
        if m := ALIAS_PROP_RE.match(line):
            aliases |= parse_aliases(m.group(1))
        if m := ID_PROP_RE.match(line):
            block_ids.add(m.group(1).lower())
    aliases.add(stem_to_title(path.stem))
    return PageInfo(path=path, canonical_title=canonical, aliases=aliases, block_ids=block_ids, heading=heading)


def build_page_index(repo: Path) -> tuple[dict[str, PageInfo], list[PageInfo], set[str]]:
    page_infos: list[PageInfo] = []
    block_ids: set[str] = set()
    for md in repo.joinpath("pages").rglob("*.md"):
        info = extract_page_info(md)
        page_infos.append(info)
        block_ids |= info.block_ids
    index: dict[str, PageInfo] = {}
    for info in page_infos:
        keys = {info.canonical_title, *info.aliases}
        for key in keys:
            index[key.strip().lower()] = info
    return index, page_infos, block_ids


def strip_markup(text: str) -> str:
    text = FENCE_RE.sub(" ", text)
    text = INLINE_CODE_RE.sub(" ", text)
    text = PAGE_REF_RE.sub(" ", text)
    text = BLOCK_REF_RE.sub(" ", text)
    text = re.sub(r"\[[^\]]+\]\([^)]+\)", " ", text)
    return text


def resolve_local_md_link(repo: Path, source: Path, target: str) -> Path | None:
    if re.match(r"^[a-z]+://", target):
        return None
    if not target.endswith(".md"):
        return None
    resolved = (source.parent / target).resolve()
    try:
        resolved.relative_to(repo.resolve())
    except ValueError:
        return None
    return resolved


def in_scope(path: Path, repo: Path, scopes: list[str]) -> bool:
    if not scopes:
        return True
    rel = str(path.relative_to(repo))
    return any(rel.startswith(scope.rstrip("/")) for scope in scopes)


def analyze_file(
    repo: Path,
    path: Path,
    index: dict[str, PageInfo],
    page_infos: list[PageInfo],
    block_ids: set[str],
    suggest_mentions: bool,
    suggest_scopes: list[str],
) -> tuple[list[str], list[str], list[str], list[str]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    broken_refs: list[str] = []
    broken_block_refs: list[str] = []
    identity_warnings: list[str] = []
    md_link_warnings: list[str] = []
    suggestions: list[str] = []
    current_info = extract_page_info(path)

    if current_info.heading:
        heading_key = current_info.heading.strip().lower()
        canonical_key = current_info.canonical_title.strip().lower()
        alias_keys = {a.lower() for a in current_info.aliases}
        if heading_key != canonical_key and heading_key not in alias_keys:
            identity_warnings.append(
                f'heading "{current_info.heading}" differs from page identity "{current_info.canonical_title}" without alias'
            )

    for ref in PAGE_REF_RE.findall(text):
        target = ref.strip()
        if target.lower() not in index:
            broken_refs.append(target)

    for block_id in BLOCK_REF_RE.findall(text):
        if block_id.lower() not in block_ids:
            broken_block_refs.append(block_id)

    for target in MD_LINK_RE.findall(text):
        resolved = resolve_local_md_link(repo, path, target)
        if not resolved:
            continue
        if resolved.suffix == ".md" and resolved.is_file():
            md_link_warnings.append(f"{target} -> prefer page reference")

    if suggest_mentions:
        cleaned = strip_markup(text)
        current_titles = {current_info.canonical_title.lower(), path.stem.lower()}
        current_titles |= {alias.lower() for alias in current_info.aliases}

        linked_targets = {ref.strip().lower() for ref in PAGE_REF_RE.findall(text)}
        seen: set[str] = set()
        for info in page_infos:
            if not in_scope(info.path, repo, suggest_scopes):
                continue
            title = info.canonical_title.strip()
            key = title.lower()
            if key in current_titles or key in linked_targets or key in seen:
                continue
            if len(title) < 4:
                continue
            pattern = re.compile(rf"(?<!\w){re.escape(title)}(?!\w)")
            if pattern.search(cleaned):
                suggestions.append(title)
                seen.add(key)

    return (
        sorted(set(broken_refs)),
        sorted(set(broken_block_refs)),
        sorted(set(identity_warnings)),
        sorted(set(md_link_warnings)),
        suggestions,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Logseq page references and likely missed links.")
    parser.add_argument("paths", nargs="+", help="Markdown files or directories to check")
    parser.add_argument("--repo", default=".", help="Repo root containing pages/")
    parser.add_argument("--suggest-mentions", action="store_true", help="Suggest likely unlinked mentions of existing pages")
    parser.add_argument("--suggest-scope", action="append", default=[], help="Restrict mention suggestions to paths under the repo, e.g. pages/AI")
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    index, page_infos, block_ids = build_page_index(repo)

    targets: list[Path] = []
    for raw in args.paths:
        p = (repo / raw).resolve() if not Path(raw).is_absolute() else Path(raw).resolve()
        if p.is_dir():
            targets.extend(sorted(p.rglob("*.md")))
        elif p.is_file():
            targets.append(p)

    broken_total = 0
    broken_block_total = 0
    identity_total = 0
    md_total = 0

    for path in targets:
        if path.suffix != ".md":
            continue
        broken, broken_blocks, identity_warnings, md_links, suggestions = analyze_file(
            repo,
            path,
            index,
            page_infos,
            block_ids,
            args.suggest_mentions,
            args.suggest_scope,
        )
        rel = path.relative_to(repo)
        print(f"FILE {rel}")
        if not broken and not broken_blocks and not identity_warnings and not md_links and not suggestions:
            print("  OK")
            continue
        if broken:
            broken_total += len(broken)
            print("  Broken page refs:")
            for item in broken:
                print(f"    - [[{item}]]")
        if broken_blocks:
            broken_block_total += len(broken_blocks)
            print("  Broken block refs:")
            for item in broken_blocks:
                print(f"    - (({item}))")
        if identity_warnings:
            identity_total += len(identity_warnings)
            print("  Page identity warnings:")
            for item in identity_warnings:
                print(f"    - {item}")
        if md_links:
            md_total += len(md_links)
            print("  Local markdown links to convert:")
            for item in md_links:
                print(f"    - {item}")
        if suggestions:
            print("  Likely unlinked mentions of existing pages:")
            for item in suggestions[:10]:
                print(f"    - {item}")

    if broken_total or broken_block_total or identity_total or md_total:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
