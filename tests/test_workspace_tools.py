from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
INIT = SKILL_ROOT / "scripts/init_workspace.py"
VALIDATE = SKILL_ROOT / "scripts/validate_workspace.py"


class WorkspaceToolsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "demo-project"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def run_command(self, script: Path, *args: object) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(script), *(str(arg) for arg in args)],
            text=True,
            capture_output=True,
            check=False,
        )

    def init(self) -> subprocess.CompletedProcess[str]:
        return self.run_command(INIT, self.root)

    def validate(self) -> subprocess.CompletedProcess[str]:
        return self.run_command(VALIDATE, self.root)

    def test_init_and_validate_real_workspace(self) -> None:
        created = self.init()
        self.assertEqual(created.returncode, 0, created.stderr)
        self.assertTrue((self.root / "AGENTS.md").is_file())
        self.assertTrue((self.root / "scripts/validate_workspace.py").is_file())
        config = json.loads((self.root / "engineering-workspace.json").read_text())
        self.assertEqual(config["project_name"], "demo-project")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("校验通过", result.stdout)

    def test_project_name_with_json_special_characters(self) -> None:
        self.root = Path(self.temp.name) / 'demo-"quoted"-project'
        created = self.init()
        self.assertEqual(created.returncode, 0, created.stderr)
        config = json.loads((self.root / "engineering-workspace.json").read_text())
        self.assertEqual(config["project_name"], 'demo-"quoted"-project')
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_reinitialize_refuses_overwrite(self) -> None:
        self.assertEqual(self.init().returncode, 0)
        agents = self.root / "AGENTS.md"
        agents.write_text("custom rule\n", encoding="utf-8")
        second = self.init()
        self.assertEqual(second.returncode, 1)
        self.assertIn("为避免覆盖", second.stderr)
        self.assertEqual(agents.read_text(encoding="utf-8"), "custom rule\n")

    def test_missing_required_document_fails(self) -> None:
        self.init()
        path = self.root / "engineering-workspace.json"
        config = json.loads(path.read_text())
        config["required_documents"] = ["docs/design/missing.md"]
        path.write_text(json.dumps(config), encoding="utf-8")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("缺少基线文档", result.stderr)

    def test_broken_relative_link_fails(self) -> None:
        self.init()
        path = self.root / "docs/design/bad.md"
        path.write_text("# Bad\n[Missing](missing.md)\n", encoding="utf-8")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("失效链接", result.stderr)

    def test_unclosed_mermaid_fails(self) -> None:
        self.init()
        path = self.root / "docs/design/bad.md"
        path.write_text("# Bad\n```mermaid\nflowchart TD\nA-->B\n", encoding="utf-8")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("Mermaid 围栏未闭合", result.stderr)

    def test_unmarked_example_fails(self) -> None:
        self.init()
        path = self.root / "docs/examples/demo.md"
        path.write_text("# Demo\n6 passed\n", encoding="utf-8")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("模拟材料缺少", result.stderr)

    def test_invalid_validation_status_fails(self) -> None:
        self.init()
        path = self.root / "docs/validation/demo.md"
        path.write_text("执行状态：NOT_RUN\n命令：无\n退出码：无\n", encoding="utf-8")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("非法或不允许的验证状态", result.stderr)

    def test_incomplete_task_contract_fails(self) -> None:
        self.init()
        path = self.root / "docs/tasks/T-001.md"
        path.write_text("# Task\n## 目标\nOnly a goal\n", encoding="utf-8")
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("任务契约缺少", result.stderr)

    def test_valid_task_and_validation_pass(self) -> None:
        self.init()
        task = (self.root / "docs/templates/task-contract.md").read_text(encoding="utf-8")
        (self.root / "docs/tasks/T-001.md").write_text(task, encoding="utf-8")
        validation = (
            "# 验证\n执行状态：PASSED\n"
            "## 实际命令与原始结果\n命令：python3 -V\n退出码：0\n关键输出：Python\n"
        )
        (self.root / "docs/validation/T-001.md").write_text(validation, encoding="utf-8")
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
