#!/usr/bin/env python3
"""Prepare the public knowledge notes for direct, uncluttered GitHub reading.

This legacy cleanup preserves existing image embeds, removes obsolete placeholder
syntax, and adds the ten public-method diagrams when missing. Source teaching
illustrations are now public and registered in docs/IMAGE_MANIFEST.json; this
script must not remove them or reintroduce the former blanket publication hold.
"""

from __future__ import annotations

import argparse
import os
import re
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge"
VISUAL_REGISTER = ROOT / "docs" / "VISUAL_ASSETS.md"

GENERIC_NOTICE = re.compile(
    r"^\s*>?\s*\[Image omitted from the public edition pending source and reuse-rights verification\.\]\s*$"
)
DESCRIPTIVE_NOTICE = re.compile(
    r"^\s*>?\s*\[Image omitted from the public edition:\s*(.+?)\.\s*"
    r"Source and reuse rights are pending verification\.\]\s*$"
)
MANIFEST_NOTICE = re.compile(
    r"^\s*-\s*\*\*Inline embed\*\*:\s*`\[Image omitted from the public edition pending source and reuse-rights verification\.\]`\s*$"
)
HEADING = re.compile(r"^(#{1,6})\s+\S")
PUBLIC_NOTE_MARKER = "> **Public image notice:**"


@dataclass(frozen=True)
class PublicVisual:
    note: str
    anchor: str
    file: str
    alt: str


PUBLIC_VISUALS = (
    PublicVisual(
        "knowledge/A-Theory/A1-Cinematography/A1-01-Shot-Scale-System.md",
        "## Eight-Level Shot Scale Contract",
        "shot-scale-ladder.svg",
        "Progressive diagram of a human subject's frame proportion across eight shot scales",
    ),
    PublicVisual(
        "knowledge/A-Theory/A1-Cinematography/A1-02-Camera-Angle-System.md",
        "### Camera Azimuth Compass",
        "camera-coordinate-system.svg",
        "Coordinate diagram of camera height, pitch, roll, and azimuth angle",
    ),
    PublicVisual(
        "knowledge/A-Theory/A2-Directing/A2-01-Blocking-and-Mise-en-Scene.md",
        "## AI Storyboarding Must Use a \"Dual-Channel\" Approach",
        "blocking-dual-channel.svg",
        "Dual-channel blocking diagram separating world-space coordinates from camera-frame projection",
    ),
    PublicVisual(
        "knowledge/A-Theory/A3-Screenwriting/A3-10-Structural-Pressure-Chain-Six-Node-Escalation.md",
        "## The Six-Node Pressure Chain",
        "story-pressure-chain.svg",
        "Six-node dramatic pressure chain progressing from deficiency to irreversible choice",
    ),
    PublicVisual(
        "knowledge/B-Practice/B2-Prompt-Engineering/B2-02-Four-Step-Workflow.md",
        "## Four-Step Workflow Overview",
        "prompt-four-step.svg",
        "Four-step prompt workflow from intent and decomposition to assembly and review return",
    ),
    PublicVisual(
        "knowledge/C-Review-and-Acceptance/C1-01-Status-and-Evidence-Levels.md",
        "## First Separate Four Classes of Fact",
        "evidence-ladder.svg",
        "Evidence-level ladder separating structure, content, real output, and reviewer acceptance",
    ),
    PublicVisual(
        "knowledge/C-Review-and-Acceptance/C1-03-Failure-Localization-and-Directed-Return.md",
        "# Failure Localization and Directed Return",
        "review-return-loop.svg",
        "Closed-loop review return back to the earliest broken decision for re-verification",
    ),
    PublicVisual(
        "knowledge/C-Review-and-Acceptance/C1-04-AI-Film-Five-Gate-Acceptance.md",
        "# Five-Gate Acceptance Check for AI Film Deliverables",
        "five-gate-film-check.svg",
        "Five-gate AI film acceptance check covering story, continuity, visuals, time and sound, and delivery",
    ),
    PublicVisual(
        "knowledge/C-Review-and-Acceptance/C1-06-Public-Knowledge-and-Image-Release-Gate.md",
        "# Public Knowledge and Image Release Gate",
        "public-image-gate.svg",
        "Five-step public image release gate covering authorship, privacy, purpose, manifest registration, and publication",
    ),
)


def relative_link(source: Path, destination: Path) -> str:
    return Path(os.path.relpath(destination, source.parent)).as_posix()


def prune_empty_heading_subtrees(lines: list[str]) -> tuple[list[str], int]:
    """Remove headings whose complete section subtree has no meaningful content."""
    headings: list[tuple[int, int]] = []
    for index, line in enumerate(lines):
        match = HEADING.match(line)
        if match:
            headings.append((index, len(match.group(1))))

    remove: set[int] = set()
    for position, (start, level) in enumerate(headings):
        end = len(lines)
        for candidate, candidate_level in headings[position + 1 :]:
            if candidate_level <= level:
                end = candidate
                break
        meaningful = any(
            line.strip() and not HEADING.match(line)
            for line in lines[start + 1 : end]
        )
        if not meaningful:
            remove.add(start)

    result = [line for index, line in enumerate(lines) if index not in remove]
    return result, len(remove)


def collapse_blank_lines(lines: list[str]) -> list[str]:
    result: list[str] = []
    for line in lines:
        if not line.strip() and result and not result[-1].strip():
            continue
        result.append(line if line.strip() else "")
    while result and not result[-1].strip():
        result.pop()
    return result


def add_page_rights_note(path: Path, lines: list[str]) -> list[str]:
    if PUBLIC_NOTE_MARKER in "\n".join(lines) or "assets" in path.relative_to(KNOWLEDGE).parts:
        return lines
    register = relative_link(path, VISUAL_REGISTER)
    note = (
        f"{PUBLIC_NOTE_MARKER} Teaching illustrations in this library are publicly released; "
        f"see [Visual Asset Register]({register}) for scope and provenance."
    )
    for index, line in enumerate(lines):
        if line.startswith("# "):
            return [*lines[: index + 1], "", note, *lines[index + 1 :]]
    raise ValueError(f"teaching note has no H1: {path.relative_to(ROOT)}")


def clean_note(path: Path, text: str) -> tuple[str, dict[str, int]]:
    stats = {"generic": 0, "descriptive": 0, "manifest": 0, "headings": 0}
    output: list[str] = []
    affected = False
    for line in text.splitlines():
        descriptive = DESCRIPTIVE_NOTICE.match(line)
        if descriptive:
            description = descriptive.group(1).strip()
            punctuation = "" if description.endswith((".", "!", "?")) else "."
            output.append(f"> **Textual visual example:** {description}{punctuation}")
            stats["descriptive"] += 1
            affected = True
            continue
        if GENERIC_NOTICE.match(line):
            stats["generic"] += 1
            affected = True
            continue
        if MANIFEST_NOTICE.match(line):
            output.append("- **Public edition image status**: Source images are managed via the public visual register.")
            stats["manifest"] += 1
            affected = True
            continue
        output.append(line)

    if not affected:
        return text, stats
    output, stats["headings"] = prune_empty_heading_subtrees(output)
    output = add_page_rights_note(path, output)
    output = collapse_blank_lines(output)
    return "\n".join(output) + "\n", stats


def embed_public_visual(visual: PublicVisual, write: bool) -> bool:
    path = ROOT / visual.note
    text = path.read_text(encoding="utf-8-sig")
    if visual.file in text:
        return False
    if text.count(visual.anchor) != 1:
        raise ValueError(f"expected one image anchor in {visual.note}: {visual.anchor!r}")
    source = ROOT / "docs" / "assets" / "knowledge" / visual.file
    if not source.is_file():
        raise FileNotFoundError(source)
    link = relative_link(path, source)
    image = f'<img src="{link}" width="100%" alt="{visual.alt}" />'
    text = text.replace(visual.anchor, f"{visual.anchor}\n\n{image}", 1)
    if write:
        path.write_text(text, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="write the prepared Markdown files")
    args = parser.parse_args()

    totals = {"files": 0, "generic": 0, "descriptive": 0, "manifest": 0, "headings": 0}
    pending: list[tuple[Path, str]] = []
    for path in sorted(KNOWLEDGE.rglob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        cleaned, stats = clean_note(path, text)
        if cleaned != text:
            totals["files"] += 1
            for key in ("generic", "descriptive", "manifest", "headings"):
                totals[key] += stats[key]
            pending.append((path, cleaned))

    if args.write:
        for path, cleaned in pending:
            path.write_text(cleaned, encoding="utf-8", newline="\n")

    embedded = sum(1 for visual in PUBLIC_VISUALS if embed_public_visual(visual, args.write))
    mode = "written" if args.write else "dry-run"
    print(f"Mode: {mode}")
    print(f"Knowledge files changed: {totals['files']}")
    print(f"Generic notices removed: {totals['generic']}")
    print(f"Descriptive notices preserved as text: {totals['descriptive']}")
    print(f"Manifest notice rows normalized: {totals['manifest']}")
    print(f"Empty headings pruned: {totals['headings']}")
    print(f"Original public visuals embedded: {embedded}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
