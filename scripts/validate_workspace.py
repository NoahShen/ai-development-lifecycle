#!/usr/bin/env python3
"""Validate structure and evidence boundaries in an AI engineering workspace."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT_TASK_SECTIONS = ("目标", "非目标", "上游依据", "允许修改", "验收", "验证命令", "必交证据", "独立审查")
DEFAULT_EXAMPLE_MARKERS = ("教学模拟", "EXAMPLE_ONLY")
DEFAULT_VALIDATION_STATUSES = ("PASSED", "FAILED", "BLOCKED")
MERMAID_HEADERS = {
    "flowchart TD",
    "flowchart TB",
    "flowchart LR",
    "flowchart RL",
    "flowchart BT",
    "sequenceDiagram",
    "stateDiagram",
    "stateDiagram-v2",
    "classDiagram",
    "erDiagram",
}
LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
MERMAID_OPEN = re.compile(r"^```mermaid\s*$", re.MULTILINE)
MERMAID_BLOCK = re.compile(r"^```mermaid\s*\n(.*?)^```\s*$", re.MULTILINE | re.DOTALL)
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__"}


def markdown_files(root: Path) -> list[Path]:
    return sorted(path for path in root.rglob("*.md") if not SKIP_DIRS.intersection(path.parts))


def check_mermaid(path: Path, text: str, errors: list[str]) -> int:
    openings = len(MERMAID_OPEN.findall(text))
    blocks = MERMAID_BLOCK.findall(text)
    if openings != len(blocks):
        errors.append(f"{path}: Mermaid 围栏未闭合或语言标记不规范")
    for source in blocks:
        lines = source.strip().splitlines()
        if not lines:
            errors.append(f"{path}: 存在空 Mermaid 图")
            continue
        header = lines[0].strip()
        if header not in MERMAID_HEADERS:
            errors.append(f"{path}: 不支持的 Mermaid 图类型头 {header!r}")
    return len(blocks)


def check_links(root: Path, path: Path, text: str, errors: list[str]) -> None:
    for raw_match in LINK_PATTERN.findall(text):
        destination = raw_match.strip().split(maxsplit=1)[0].strip("<>")
        if not destination or destination.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        if "${" in destination or "<" in raw_match or ">" in raw_match:
            continue
        local = destination.split("#", 1)[0].split("?", 1)[0]
        if not local:
            continue
        candidate = Path(local)
        if candidate.is_absolute():
            errors.append(f"{path}: 使用机器绝对链接 {local}")
            continue
        resolved = (path.parent / candidate).resolve()
        try:
            resolved.relative_to(root.resolve())
        except ValueError:
            errors.append(f"{path}: 相对链接越出项目 {local}")
            continue
        if not resolved.exists():
            errors.append(f"{path}: 失效链接 {local}")


def headings(text: str) -> list[str]:
    return re.findall(r"^#{1,6}\s+(.+)$", text, re.MULTILINE)


def validate(root: Path) -> tuple[list[str], int, int]:
    errors: list[str] = []
    config_path = root / "engineering-workspace.json"
    for required in ("AGENTS.md", "README.md", "engineering-workspace.json"):
        if not (root / required).is_file():
            errors.append(f"缺少必需文件：{required}")
    if not config_path.is_file():
        return errors, len(markdown_files(root)), 0

    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        return [f"engineering-workspace.json 无法解析：{exc}"], 0, 0
    if config.get("schema_version") != 1:
        errors.append("engineering-workspace.json 的 schema_version 必须为 1")

    required_documents = config.get("required_documents", [])
    if not isinstance(required_documents, list) or not all(isinstance(item, str) for item in required_documents):
        errors.append("required_documents 必须是相对路径字符串数组")
        required_documents = []
    for relative in required_documents:
        candidate = Path(relative)
        if candidate.is_absolute() or ".." in candidate.parts:
            errors.append(f"required_documents 含非法路径：{relative}")
        elif not (root / candidate).is_file():
            errors.append(f"缺少基线文档：{relative}")

    files = markdown_files(root)
    mermaid_count = 0
    for path in files:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{path}: 不是 UTF-8 Markdown：{exc}")
            continue
        mermaid_count += check_mermaid(path, text, errors)
        check_links(root, path, text, errors)

    task_sections = tuple(config.get("task_sections", DEFAULT_TASK_SECTIONS))
    for path in sorted((root / "docs/tasks").rglob("*.md")) if (root / "docs/tasks").exists() else []:
        if path.name == "README.md":
            continue
        titles = headings(path.read_text(encoding="utf-8"))
        for section in task_sections:
            if not any(section in title for title in titles):
                errors.append(f"{path}: 任务契约缺少包含“{section}”的章节")

    example_markers = tuple(config.get("example_markers", DEFAULT_EXAMPLE_MARKERS))
    examples_dir = root / "docs/examples"
    if examples_dir.exists():
        for path in sorted(examples_dir.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            if not any(marker in text for marker in example_markers):
                errors.append(f"{path}: 模拟材料缺少教学模拟/EXAMPLE_ONLY 标记")

    statuses = tuple(config.get("validation_statuses", DEFAULT_VALIDATION_STATUSES))
    validation_dir = root / "docs/validation"
    if validation_dir.exists():
        status_pattern = re.compile(r"执行状态\s*[:：]\s*([A-Z_]+)")
        for path in sorted(validation_dir.rglob("*.md")):
            if path.name == "README.md":
                continue
            text = path.read_text(encoding="utf-8")
            match = status_pattern.search(text)
            if not match:
                errors.append(f"{path}: 真实验证记录缺少执行状态")
            elif match.group(1) not in statuses:
                errors.append(f"{path}: 非法或不允许的验证状态 {match.group(1)}")
            if "命令" not in text or "退出码" not in text:
                errors.append(f"{path}: 真实验证记录缺少实际命令或退出码")

    return errors, len(files), mermaid_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="工作区根目录")
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"校验失败：不是目录：{root}", file=sys.stderr)
        return 2
    errors, file_count, mermaid_count = validate(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"校验失败：{len(errors)} 个问题；扫描 {file_count} 份 Markdown、{mermaid_count} 张 Mermaid 图。", file=sys.stderr)
        return 1
    print(f"校验通过：{file_count} 份 Markdown、{mermaid_count} 张 Mermaid 图；必需文件与证据边界检查通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
