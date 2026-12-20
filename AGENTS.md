# AGENTS.md

## 仓库目的与当前状态

本仓库是 `ai-development-lifecycle` Skill，提供从项目目标到设计、Agent 协作开发、验收、发布、运维和退役的可复用规范。

当前是文档候选版本。独立 Reviewer 尚未完成审查；不得把实现者自检、自动化测试或 CI 通过写成独立审查通过。

## 阅读顺序

1. [README.md](README.md)：仓库内容与开发实现链文件定位。
2. [SKILL.md](SKILL.md)：生命周期主入口与不可妥协规则。
3. `references/01` 至 `references/08`：按任务需要阅读对应规范。
4. 开发协作必须阅读 [references/04-increments-implementation-review.md](references/04-increments-implementation-review.md)，它是本仓库开发实现链的唯一权威。
5. 使用 `templates/` 中对应任务、审查、验收、发布或角色提示词模板。
6. [VALIDATION.md](VALIDATION.md)：真实验证范围和未验证事项。
7. [REVIEW_HANDOFF.md](REVIEW_HANDOFF.md)：独立审查交接与重点风险。

跨文档规则只在权威出处完整维护；本文件不复制整套规则。项目事实、流程、模板和确定性工具分别归位。

## 目录职责

- `references/`：生命周期各阶段的权威规则。
- `templates/`：可复制填写的文档与角色提示词，不是实际项目验收证据。
- `scripts/`：工作区初始化和结构校验。
- `tests/`：现有自动化测试。
- `VALIDATION.md`：本仓库真实验证记录与边界。

## 修改约束

- 修改生命周期或开发流程时，同步修改对应 Mermaid 图、模板、交叉引用和审查交接。
- 修改角色职责、门禁或任务状态时，同步检查 `references/04`、三份角色提示词、任务/审查模板和项目协作模板。
- 跨项目 `AGENTS.md` 只指向项目协作规范，不复制整套规则。
- 不引入机器绝对路径，不写入密钥或真实敏感数据。
- 模拟结果只能放明确标注的示例目录，不得写入真实验证结论。
- 未实际执行的命令、测试、渲染、目标环境验证和审查必须保留为未验证。

## 常用命令

```bash
python3 -m unittest discover -s tests -v
python3 scripts/init_workspace.py /path/to/new-project
python3 scripts/validate_workspace.py /path/to/new-project
```

命令存在不代表本轮已经运行或通过；实际结果以 `VALIDATION.md` 和对应 CI 运行为准。

## 完成标准

文档修改至少核对：生命周期覆盖、单一权威出处、链接有效、图与文字一致、旧项目名无残留、任务跨会话恢复规则、Reviewer 两阶段顺序、Task/Integration Review 分层和验证状态真实。任何开发任务仍须遵守独立 Reviewer 门禁；本仓库自身的独立审查完成前，保持候选状态。
