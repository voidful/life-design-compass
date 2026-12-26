#!/usr/bin/env python3
"""Validate the life-design-compass Agent Skill using only the stdlib."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
IGNORED_PARTS = {".git", "__pycache__", "dist", ".private"}
LOCAL_NOTES = (".local.md", ".local.yaml", ".local.yml")
IGNORED_NAMES = {".DS_Store"}
IGNORED_SUFFIXES = {".pyc", ".pyo"}


def parse_frontmatter(text: str) -> dict[str, object]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("SKILL.md frontmatter is not closed")

    data: dict[str, object] = {}
    stack: list[tuple[int, dict[str, object]]] = [(-1, data)]
    for raw_line in text[4:end].splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = raw_line.strip()
        if ":" not in line:
            raise ValueError(f"Unsupported frontmatter line: {raw_line!r}")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        while stack and indent <= stack[-1][0]:
            stack.pop()
        if not stack:
            raise ValueError(f"Invalid indentation near {raw_line!r}")
        parent = stack[-1][1]
        if value == "":
            child: dict[str, object] = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            if (value.startswith('"') and value.endswith('"')) or (
                value.startswith("'") and value.endswith("'")
            ):
                value = value[1:-1]
            parent[key] = value
    return data


def is_payload(path: Path, root: Path, include_manifest: bool = True) -> bool:
    relative = path.relative_to(root)
    if path.is_symlink() or path.name.endswith(LOCAL_NOTES):
        return False
    if not path.is_file() or any(part in IGNORED_PARTS for part in relative.parts):
        return False
    if path.name in IGNORED_NAMES or path.suffix in IGNORED_SUFFIXES:
        return False
    if not include_manifest and relative.as_posix() == "MANIFEST.json":
        return False
    return True


def payload_files(root: Path, include_manifest: bool = True) -> list[Path]:
    return sorted(
        (path for path in root.rglob("*") if is_payload(path, root, include_manifest)),
        key=lambda path: path.relative_to(root).as_posix(),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_manifest(root: Path, metadata: dict[str, object]) -> list[str]:
    errors: list[str] = []
    path = root / "MANIFEST.json"
    if not path.is_file():
        return ["Missing MANIFEST.json"]
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid MANIFEST.json: {exc}"]

    if manifest.get("name") != root.name:
        errors.append("MANIFEST.json name does not match the skill directory")
    skill_meta = metadata.get("metadata")
    version = skill_meta.get("version") if isinstance(skill_meta, dict) else None
    if manifest.get("version") != version:
        errors.append("MANIFEST.json version does not match SKILL.md metadata.version")
    if manifest.get("hash_algorithm") != "sha256":
        errors.append("MANIFEST.json must declare sha256")

    declared_map = manifest.get("files")
    if not isinstance(declared_map, dict):
        errors.append("MANIFEST.json files must be an object")
        return errors

    expected = {
        item.relative_to(root).as_posix()
        for item in payload_files(root, include_manifest=False)
    }
    declared = set(declared_map)
    if expected != declared:
        missing = sorted(expected - declared)
        extra = sorted(declared - expected)
        errors.append(f"Manifest file set mismatch; missing={missing}, extra={extra}")
    for relative, wanted in declared_map.items():
        if relative not in expected:
            continue
        file_path = root / relative
        if not file_path.is_file():
            continue
        got = sha256_file(file_path)
        if got != wanted:
            errors.append(f"Manifest checksum mismatch: {relative}")
    return errors


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    warnings: list[str] = []
    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        return ["Missing SKILL.md"]

    text = skill_path.read_text(encoding="utf-8")
    try:
        meta = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]

    name = meta.get("name")
    description = meta.get("description")
    if not isinstance(name, str) or not name:
        errors.append("Frontmatter field 'name' is required")
    else:
        if name != root.name:
            errors.append(f"Frontmatter name {name!r} must match directory {root.name!r}")
        if len(name) > 64 or not NAME_RE.fullmatch(name):
            errors.append("Frontmatter name must be <=64 chars and use lowercase letters, numbers, single hyphens")

    if not isinstance(description, str) or not description.strip():
        errors.append("Frontmatter field 'description' is required")
    elif len(description) > 1024:
        errors.append(f"Description is {len(description)} chars; maximum is 1024")

    metadata = meta.get("metadata")
    compatibility = meta.get("compatibility")
    if compatibility is None and isinstance(metadata, dict):
        compatibility = metadata.get("compatibility")
    if isinstance(compatibility, str) and len(compatibility) > 500:
        errors.append("Compatibility must be <=500 chars")

    if len(text.splitlines()) >= 500:
        errors.append("SKILL.md must stay under 500 lines")

    required = [
        ".gitignore",
        "README.md",
        "LICENSE",
        "NOTICE.md",
        "CHANGELOG.md",
        "VALIDATION.md",
        "MANIFEST.json",
        "references/method.md",
        "references/interview-guide.md",
        "references/safety-and-boundaries.md",
        "references/zh-TW-style.md",
        "references/research-notes.md",
        "templates/session-state.yaml",
        "templates/life-dashboard.md",
        "templates/good-time-journal.md",
        "templates/odyssey-plan.md",
        "templates/prototype-card.md",
        "templates/return-card.md",
        "templates/blueprint-outline.md",
        "evals/evals.json",
    ]
    for rel in required:
        if not is_payload(root / rel, root):
            errors.append(f"Missing required file: {rel}")

    for markdown in root.rglob("*.md"):
        if not is_payload(markdown, root):
            continue
        content = markdown.read_text(encoding="utf-8")
        for target in LINK_RE.findall(content):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (markdown.parent / target_path).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(f"Link escapes skill directory: {markdown.relative_to(root)} -> {target}")
                continue
            if not resolved.exists():
                errors.append(f"Broken relative link: {markdown.relative_to(root)} -> {target}")

    eval_path = root / "evals/evals.json"
    if eval_path.is_file():
        try:
            evals = json.loads(eval_path.read_text(encoding="utf-8"))
            if not isinstance(evals, list) or not evals:
                errors.append("evals/evals.json must be a non-empty JSON array")
            else:
                seen: set[str] = set()
                for index, case in enumerate(evals):
                    if not isinstance(case, dict):
                        errors.append(f"Eval #{index + 1} must be an object")
                        continue
                    case_id = case.get("id")
                    if not isinstance(case_id, str) or not case_id:
                        errors.append(f"Eval #{index + 1} has no id")
                    elif case_id in seen:
                        errors.append(f"Duplicate eval id: {case_id}")
                    else:
                        seen.add(case_id)
                    if not isinstance(case.get("prompt"), str):
                        errors.append(f"Eval {case_id or index + 1} has no prompt")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid evals/evals.json: {exc}")

    scan_files = [root / "SKILL.md", root / "README.md"]
    scan_files.extend(
        path
        for path in (root / "references").glob("*.md")
        if path.name != "zh-TW-style.md"
    )
    scan_files.extend((root / "templates").glob("*.md"))
    high_risk_terms = [
        "台灣",
        "用戶",
        "數據",
        "信息",
        "視頻",
        "軟件",
        "硬件",
        "服務器",
        "網絡",
        "鏈接",
        "獲取",
        "通過做",
        "實現",
        "運行",
        "優化",
        "點擊",
        "配置",
        "接口",
        "組件",
        "客戶端",
        "代碼",
        "源碼",
        "默認",
        "打印",
        "內存",
        "光標",
        "字節",
        "文件夾",
        "回調",
        "博客",
        "帖子",
        "移動端",
        "人工智能",
        "基於",
    ]
    for source in scan_files:
        if not is_payload(source, root):
            continue
        content = source.read_text(encoding="utf-8")
        for term in high_risk_terms:
            if term in content:
                warnings.append(f"Potential non-Taiwan terminology in {source.relative_to(root)}: {term}")

    errors.extend(check_manifest(root, meta))

    if warnings:
        for warning in warnings:
            print(f"WARNING: {warning}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"PASS: {root.name} is structurally valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
