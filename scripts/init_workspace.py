#!/usr/bin/env python3
"""Create a non-destructive AI engineering workspace from this skill."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

DIRECTORIES = (
    "docs/design/modules",
    "docs/adr",
    "docs/tasks",
    "docs/reviews",
    "docs/milestones",
    "docs/validation",
    "docs/examples",
    "docs/release",
    "docs/operations",
    "docs/templates",
    "src",
    "tests",
    "skills",
    "scripts",
)

README = """# {project_name}

本项目使用 AI Development Lifecycle 工作区。当前处于项目构思阶段，尚未形成业务实现或验收结论。

## 推进顺序

1. `docs/01-project-one-pager.md`
2. `docs/design/01-core-use-cases.md`
3. `docs/design/02-architecture-and-modules.md`
4. `docs/design/modules/`
5. `docs/design/04-domain-entities.md`
6. `docs/design/05-database-schema.md`
7. 当前增量的任务契约、分支与实现交付、确定性检查、独立审查、里程碑验收、发布与运行记录

模板位于 `docs/templates/`。形成基线的文档加入 `engineering-workspace.json` 的 `required_documents`。

## 校验

```bash
python3 scripts/validate_workspace.py .
```

校验只覆盖结构和部分证据规则，不能替代设计评审、测试、Mermaid 渲染、独立审查或安全验收。
"""

DESIGN_INDEX = """# 设计索引与阶段门禁

按以下顺序建立并确认设计，不得让下游 Agent 自行补上游规则：

1. 核心用例。
2. 架构与模块划分。
3. 分模块详细设计。
4. 核心 Entity。
5. 表与持久化设计。

架构、流程、状态、Entity、表和发布恢复路径使用 Mermaid 图；修改规则必须同步改图。

将已形成 BASELINE 的文件加入根目录 `engineering-workspace.json` 的 `required_documents`。历史文档标记 SUPERSEDED，不覆盖当前基线。
"""

EXAMPLES_README = """# 教学模拟材料（EXAMPLE_ONLY）

本目录只放教学模拟、示例输出和虚构审查。每个文件首屏必须保留“教学模拟”或 `EXAMPLE_ONLY` 标记，并写明未执行。

本目录内容不能用于技术选型、任务验收、发布或上线依据。真实结果放 `docs/validation/`。
"""

VALIDATION_README = """# 真实验证记录

本目录只放实际执行的结果。每条记录包含执行状态、环境、实际命令、退出码、关键原始输出、最终事实和未覆盖范围。

`NOT_RUN` 不属于真实验证结果；未执行事项留在任务或验收矩阵中。状态只能为 PASSED、FAILED 或 BLOCKED。
"""

REVIEWS_README = """# 独立审查记录

本目录只放未参与实现的 Reviewer 对实际 Diff、规格、测试有效性和真实证据作出的审查。实现者自审、同一上下文重读、CI 或测试不能放在这里冒充独立审查。

无法提供独立 Reviewer 时，在任务契约标记 BLOCKED 和 BLOCKED_UNAVAILABLE 并升级人工，不创建虚假的通过记录。
"""

MILESTONES_README = """# 里程碑代码验收记录

本目录保存锚定最终代码基线的验收说明，以及到验收矩阵、构建产物、CI/CD、发布记录和运行手册的追溯链接。只给仓库路径或测试通过结论不算里程碑交付。
"""


def build_files(skill_root: Path, target: Path) -> dict[Path, str]:
    project_name = target.resolve().name
    today = date.today().isoformat()
    replacements = {"${PROJECT_NAME}": project_name, "${DATE}": today}
    templates = skill_root / "templates"

    def render(text: str) -> str:
        for key, value in replacements.items():
            text = text.replace(key, value)
        return text

    files: dict[Path, str] = {
        target / "AGENTS.md": render((templates / "AGENTS.template.md").read_text(encoding="utf-8")),
        target / "README.md": README.format(project_name=project_name),
        target / "docs/design/README.md": DESIGN_INDEX,
        target / "docs/examples/README.md": EXAMPLES_README,
        target / "docs/validation/README.md": VALIDATION_README,
        target / "docs/reviews/README.md": REVIEWS_README,
        target / "docs/milestones/README.md": MILESTONES_README,
        target / "scripts/validate_workspace.py": (skill_root / "scripts/validate_workspace.py").read_text(encoding="utf-8"),
    }
    for template in sorted(templates.iterdir()):
        if template.name == "AGENTS.template.md" or not template.is_file():
            continue
        if template.name == "engineering-workspace.json":
            destination = target / "engineering-workspace.json"
        elif template.name == "development-collaboration.md":
            destination = target / "docs/development-collaboration.md"
        else:
            destination = target / "docs/templates" / template.name
        if template.name == "engineering-workspace.json":
            parsed = json.loads(template.read_text(encoding="utf-8"))
            parsed["project_name"] = project_name
            parsed["created_at"] = today
            content = json.dumps(parsed, ensure_ascii=False, indent=2) + "\n"
        else:
            content = render(template.read_text(encoding="utf-8"))
        files[destination] = content
    return files


def initialize(skill_root: Path, target: Path) -> int:
    if target.exists() and not target.is_dir():
        raise ValueError(f"目标不是目录：{target}")
    if target.resolve() == skill_root.resolve():
        raise ValueError("不能在 Skill 仓库自身初始化工作区")

    files = build_files(skill_root, target)
    conflicts = [path for path in files if path.exists()]
    if conflicts:
        names = ", ".join(str(path.relative_to(target)) for path in conflicts)
        raise FileExistsError(f"为避免覆盖，未写入任何文件。冲突：{names}")

    for directory in DIRECTORIES:
        (target / directory).mkdir(parents=True, exist_ok=True)
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(content)

    config_path = target / "engineering-workspace.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    assert config["project_name"] == target.resolve().name
    print(f"已初始化 {target}：{len(files)} 个文件，{len(DIRECTORIES)} 组目录。")
    print("下一步：填写项目一页纸，并运行 python3 scripts/validate_workspace.py .")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="新项目目录；已有文件不会被覆盖")
    args = parser.parse_args()
    skill_root = Path(__file__).resolve().parent.parent
    try:
        return initialize(skill_root, args.target)
    except (ValueError, FileExistsError, OSError, json.JSONDecodeError) as exc:
        print(f"初始化失败：{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
