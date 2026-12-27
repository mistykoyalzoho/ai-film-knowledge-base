#!/usr/bin/env python3
"""Zero-dependency search and lookup CLI for the pure-English AI Film Knowledge Base."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[3]
CORPUS_ROOT = (
    PLUGIN_ROOT
    if (PLUGIN_ROOT / "knowledge").is_dir()
    else (PLUGIN_ROOT / "corpus")
)
KNOWLEDGE_DIR = CORPUS_ROOT / "knowledge"
MANIFEST_PATH = CORPUS_ROOT / "docs" / "IMAGE_MANIFEST.json"
CJK_RE = re.compile(r"[\u2e80-\u9fff\uf900-\ufaff\u3000-\u30ff\uff00-\uffef\uac00-\ud7af]")


def iter_notes() -> list[Path]:
    return sorted(KNOWLEDGE_DIR.rglob("*.md"))


def note_title(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def cmd_list(group_filter: str | None) -> int:
    filt = group_filter.upper() if group_filter else None
    notes = iter_notes()
    shown = 0
    for p in notes:
        rel = p.relative_to(CORPUS_ROOT).as_posix()
        stem = p.stem.upper()
        if filt and not (
            stem.startswith(filt)
            or f"/{filt}" in rel.upper()
            or rel.upper().startswith(f"KNOWLEDGE/{filt}")
        ):
            continue
        print(f"{p.stem} | {note_title(p)} | {p}")
        shown += 1
    print(f"\nTotal matched notes: {shown}")
    return 0


def cmd_id(note_id: str) -> int:
    prefix = note_id.strip().upper()
    matches = [p for p in iter_notes() if p.stem.upper().startswith(prefix)]
    if not matches:
        print(f"No note found matching ID prefix: {note_id}", file=sys.stderr)
        return 1
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8")) if MANIFEST_PATH.exists() else {}
    images = manifest.get("images", []) if isinstance(manifest, dict) else []
    for p in matches:
        rel = p.relative_to(CORPUS_ROOT).as_posix()
        text = p.read_text(encoding="utf-8")
        headings = [ln.strip() for ln in text.splitlines() if re.match(r"^#{1,3}\s+", ln)]
        print(f"PATH:  {p}")
        print(f"REL:   {rel}")
        print(f"TITLE: {note_title(p)}")
        print("HEADINGS:")
        for h in headings[:25]:
            print(f"  {h}")
        if len(headings) > 25:
            print(f"  ... (+{len(headings) - 25} more)")
        linked_imgs = []
        for img in images:
            embeds = img.get("knowledge_embeds") or []
            if any(rel in str(e) or prefix in str(e).upper() for e in embeds):
                linked_imgs.append(img)
        print(f"IMAGES ({len(linked_imgs)}):")
        for img in linked_imgs[:15]:
            img_rel = img.get("file") or img.get("path", "")
            img_path = CORPUS_ROOT / img_rel
            print(f"  - {img.get('alt', '(no alt)')} -> {img_path}")
        if len(linked_imgs) > 15:
            print(f"  ... (+{len(linked_imgs) - 15} more; use `images {note_id}` to list all)")
        print()
    return 0


def cmd_search(terms: list[str], limit: int = 20) -> int:
    if not terms:
        print("Usage: search_kb.py search <query...>", file=sys.stderr)
        return 2
    query = " ".join(terms).strip().lower()
    tokens = [t for t in re.split(r"\s+", query) if t]
    scored = []
    for p in iter_notes():
        text = p.read_text(encoding="utf-8")
        low = text.lower()
        if not all(tok in low for tok in tokens):
            continue
        title = note_title(p)
        score = 0
        if query in title.lower():
            score += 20
        score += sum(5 for tok in tokens if tok in title.lower())
        hits = []
        for idx, line in enumerate(text.splitlines(), 1):
            ll = line.lower()
            if query in ll or all(tok in ll for tok in tokens):
                score += 3 if line.startswith("#") else 1
                if len(hits) < 3:
                    hits.append((idx, line.strip()[:140]))
        if not hits:
            for idx, line in enumerate(text.splitlines(), 1):
                if any(tok in line.lower() for tok in tokens):
                    hits.append((idx, line.strip()[:140]))
                    if len(hits) >= 2:
                        break
        scored.append((score, p, title, hits))

    scored.sort(key=lambda x: (-x[0], x[1].name))
    for score, p, title, hits in scored[:limit]:
        print(f"[{score:3d}] {p.stem} — {title}")
        print(f"      {p}")
        for idx, snippet in hits:
            print(f"      L{idx}: {snippet}")
    print(f"\nMatched {len(scored)} note(s) (showing up to {limit}).")
    return 0


def cmd_images(terms: list[str], limit: int = 30) -> int:
    if not MANIFEST_PATH.exists():
        print(f"Missing manifest: {MANIFEST_PATH}", file=sys.stderr)
        return 1
    query_tokens = [t.lower() for t in terms if t.strip()]
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    images = manifest.get("images", []) if isinstance(manifest, dict) else []
    matched = []
    for img in images:
        img_rel = str(img.get("file") or img.get("path", ""))
        blob = " ".join([
            img_rel,
            str(img.get("alt", "")),
            str(img.get("category", "")),
            " ".join(str(x) for x in (img.get("knowledge_embeds") or [])),
        ]).lower()
        if all(tok in blob for tok in query_tokens):
            matched.append(img)
    for img in matched[:limit]:
        img_rel = img.get("file") or img.get("path", "")
        full = CORPUS_ROOT / img_rel
        print(f"- {img.get('alt', '(no alt)')}")
        print(f"  file: {full}")
        embeds = img.get("knowledge_embeds") or []
        if embeds:
            print(f"  used_in: {', '.join(str(e) for e in embeds[:3])}")
    print(f"\nMatched {len(matched)} image(s) (showing up to {limit}).")
    return 0


def cmd_verify() -> int:
    notes = iter_notes()
    cjk_hits = 0
    for p in notes:
        if CJK_RE.search(p.read_text(encoding="utf-8")):
            cjk_hits += 1
    sha = "unknown"
    origin = "unknown"
    try:
        sha = subprocess.check_output(["git", "-C", str(CORPUS_ROOT), "rev-parse", "--short", "HEAD"], text=True).strip()
        origin = subprocess.check_output(["git", "-C", str(CORPUS_ROOT), "remote", "get-url", "origin"], text=True).strip()
    except Exception:
        pass
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8")) if MANIFEST_PATH.exists() else {}
    img_count = len(manifest.get("images", [])) if isinstance(manifest, dict) else 0
    print(f"Corpus root: {CORPUS_ROOT}")
    print(f"Origin:      {origin}")
    print(f"Commit:      {sha}")
    print(f"Notes:       {len(notes)}")
    print(f"Images:      {img_count}")
    print(f"CJK files:   {cjk_hits}")
    return 0 if cjk_hits == 0 and len(notes) == 105 else 1


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: search_kb.py <list [group] | id <NOTE_ID> | search <query...> | images <query...> | verify>")
        return 2
    cmd = sys.argv[1].lower()
    if cmd == "list":
        return cmd_list(sys.argv[2] if len(sys.argv) > 2 else None)
    if cmd == "id" and len(sys.argv) >= 3:
        return cmd_id(sys.argv[2])
    if cmd == "search":
        return cmd_search(sys.argv[2:])
    if cmd == "images":
        return cmd_images(sys.argv[2:])
    if cmd == "verify":
        return cmd_verify()
    print("Unknown command or missing arguments.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
