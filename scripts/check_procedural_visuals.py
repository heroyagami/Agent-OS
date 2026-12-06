#!/usr/bin/env python3
"""Static checks for the Procedural Visuals Skill and its starter contract."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "skills/procedural-visuals/SKILL.md",
    "skills/procedural-visuals/references/openprocessing-catalog.md",
    "skills/procedural-visuals/references/p5js-techniques.md",
    "skills/procedural-visuals/references/visual-effects-library.md",
    "skills/procedural-visuals/references/licensing-rules.md",
    "templates/p5js-starter/README.md",
    "templates/p5js-starter/index.html",
    "templates/p5js-starter/sketch.js",
)


def main():
    errors = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            errors.append(f"{relative}: required file missing")

    skill_path = ROOT / "skills/procedural-visuals/SKILL.md"
    skill = skill_path.read_text(encoding="utf-8") if skill_path.exists() else ""
    match = re.match(
        r"\A---\nname: procedural-visuals\ndescription: ([^\n]+)\n---\n",
        skill,
    )
    if not match:
        errors.append("SKILL.md: invalid simple YAML frontmatter")
    elif "用于" not in match.group(1) or len(match.group(1)) > 1024:
        errors.append("SKILL.md: description needs a concrete trigger")

    if len(skill.splitlines()) >= 100:
        errors.append("SKILL.md: keep the Skill below 100 lines")
    for target in (
        "references/openprocessing-catalog.md",
        "references/p5js-techniques.md",
        "references/visual-effects-library.md",
        "references/licensing-rules.md",
        "../../templates/p5js-starter/README.md",
    ):
        if target not in skill:
            errors.append(f"SKILL.md: missing reference {target}")

    license_path = ROOT / "skills/procedural-visuals/references/licensing-rules.md"
    license_text = license_path.read_text(encoding="utf-8") if license_path.exists() else ""
    for marker in ("LGPL 2.1", "CC BY-NC-SA 4.0", "未知/待确认", "OpenProcessing"):
        if marker not in license_text:
            errors.append(f"licensing-rules.md: missing {marker}")

    catalog_path = ROOT / "skills/procedural-visuals/references/openprocessing-catalog.md"
    catalog = catalog_path.read_text(encoding="utf-8") if catalog_path.exists() else ""
    for marker in ("作者", "作品 URL", "访问日期", "许可证", "仅灵感参考"):
        if marker not in catalog:
            errors.append(f"openprocessing-catalog.md: missing {marker}")

    index_path = ROOT / "templates/p5js-starter/index.html"
    index = index_path.read_text(encoding="utf-8") if index_path.exists() else ""
    if "p5@1.11.3" not in index or "sketch.js" not in index:
        errors.append("index.html: p5 version must be pinned and sketch.js loaded")

    sketch_path = ROOT / "templates/p5js-starter/sketch.js"
    sketch = sketch_path.read_text(encoding="utf-8") if sketch_path.exists() else ""
    for marker in ("noLoop();", "redraw();", "window.__setRenderTime", "LOOP_SECONDS"):
        if marker not in sketch:
            errors.append(f"sketch.js: missing deterministic render contract {marker}")
    if re.search(r"\b(?:random|Math\.random)\s*\(", sketch):
        errors.append("sketch.js: unseeded random calls are not allowed in deterministic starter")

    router = (ROOT / "core/task-router.md").read_text(encoding="utf-8")
    video = (ROOT / "skills/video-production/SKILL.md").read_text(encoding="utf-8")
    if "../skills/procedural-visuals/SKILL.md" not in router:
        errors.append("task-router.md: missing procedural-visuals route")
    if "../procedural-visuals/SKILL.md" not in video:
        errors.append("video-production Skill: missing procedural-visuals integration")

    if errors:
        print("FAIL\n" + "\n".join(errors))
        return 1
    print("PASS: Procedural Visuals Skill, licensing references, pinned starter and deterministic render contract.")
    print("Scope: static checks only; browser rendering, export, and third-party license status are not validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
