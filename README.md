# AI Development Lifecycle

`ai-development-lifecycle` 是一套可复用的 AI 软件全生命周期 Skill：从“是否应该开发”开始，经过目标、核心用例、架构、模块详细设计、Entity 和表设计，再进入仓库与 Agent 协作开发、独立审查、质量安全验收、CI/CD、发布、运维、变更、事故和退役。

当前状态：**文档候选版本，尚未完成独立 Reviewer 审查**。真实验证及其边界见 [VALIDATION.md](VALIDATION.md)；交给其他 Agent 复核的阅读顺序见 [REVIEW_HANDOFF.md](REVIEW_HANDOFF.md)。

## 解决什么问题

AI 可以很快生成代码，也能很快生成看似完整的文档、测试和审查结论。本规范用四类约束降低“看起来完成”的风险：

- **阶段门禁**：上游规则没有明确，下游不得自行补全；设计完成不能直接跳发布。
- **可执行开发链**：Principal 默认直接开发，Worker 只在确有并行收益时创建；任务按业务边界拆分并可跨会话恢复，Reviewer 先独立初审再核对实现者证据。
- **证据链**：任务、代码、检查、审查、里程碑、产物、发布和运行结果可以互相追踪。
- **风险裁剪**：小项目可以减少文档和仪式，但不能删除实际开发、独立审查和真实证据。

## 生命周期覆盖

1. **目标与设计**：项目一页纸 → 核心用例 → 架构与模块 → 分模块详细设计 → 核心 Entity → 表设计。
2. **仓库与开发**：仓库基线 → 增量与任务契约 → 分支/工作区 → Principal 直接开发或 Worker 委派 → 整合与实现交付。
3. **检查与审查**：最终候选 Diff 的确定性检查 → Reviewer 独立初审 → 证据核对与 Task Review → 修复与定向复核；无独立 Reviewer 时阻塞并升级人工。
4. **验收与交付**：任务完成 → 适用 Integration Review → 里程碑代码验收说明 → 验收矩阵 → 可追溯构建产物 → CI/CD。
5. **发布与运行**：发布与恢复路径 → 发布记录 → 运行手册 → 运维变更 → 事故复盘 → 退役。

主入口和生命周期图见 [SKILL.md](SKILL.md)。

## 开发实现链在哪里

- [增量、实现与独立审查规范](references/04-increments-implementation-review.md)：唯一开发协作流程权威，包含任务跨会话恢复、Principal/Worker 职责、Reviewer 两阶段独立审查、Task/Integration Review、阻塞升级和里程碑衔接。
- [仓库与 Agent 协作规范](references/03-repository-and-agent-collaboration.md)：目录、精简 `AGENTS.md`、角色提示词和交接物。
- [任务契约](templates/task-contract.md)、[Worker 委派单](templates/worker-assignment.md)、[实现交付包](templates/implementation-handoff.md)、[独立审查证据](templates/review-evidence.md)：可直接填写的执行交接物。
- [里程碑代码验收说明](templates/milestone-acceptance.md)、[验收矩阵](templates/acceptance-matrix.md)、[发布记录](templates/release-record.md)、[运行手册](templates/runbook.md)：从最终代码到发布运维的追溯。
- 可复用角色提示词：[Principal](templates/principal-system-prompt.md)、[Worker](templates/worker-system-prompt.md)、[Reviewer](templates/reviewer-system-prompt.md)。

早期协作文档融入自 Noah Shen《Agent 协作开发框架与规范 v2.0》（2026-12-17）及其三份独立角色提示词。**现行 Agent 协作规范以本仓库为唯一权威来源**，知识库只保留本仓库入口，不维护第二份规范。

## 仓库内容

- `SKILL.md`：Skill 主入口、不可妥协规则、生命周期和完成条件。
- `references/`：生命周期治理、设计、仓库协作、实现审查、质量验收、CI/CD 运维、证据变更和项目裁剪。
- `templates/`：设计、ADR、任务、委派、交付、审查、里程碑、验收、发布、运行、事故和角色提示词模板。
- `scripts/`：非覆盖式工作区初始化与结构校验工具。
- `tests/`：现有工具包的自动化测试。
- `.github/workflows/validate.yml`：推送和变更请求时运行现有测试与工作区冒烟检查。
- `VALIDATION.md`：区分历史验证、本轮文档检查、目标环境验证和未完成的独立审查。

## 使用方式

不同 Agent 产品的 Skill 自动发现目录并不统一。可以把整个目录放入 Agent 支持的 Skill 目录，或复制到项目 `skills/ai-development-lifecycle/`，并在项目 `AGENTS.md` 中显式写明加载路径。不要假设所有 Agent 都会自动加载。

初始化新项目：

```bash
python3 scripts/init_workspace.py /path/to/new-project
```

初始化只创建缺失文件；发现冲突会整体停止，不覆盖现有工作。校验项目：

```bash
python3 scripts/validate_workspace.py /path/to/new-project
```

`engineering-workspace.json` 中的 `required_documents` 初始为空。将已形成基线的文档逐阶段加入，校验脚本就会把缺漏当作错误，而不是在空项目初始化时制造无意义失败。

## 验证本仓库

```bash
python3 -m unittest discover -s tests -v
```

校验工具只提供确定性辅助，不能判断业务语义、图是否正确、测试是否充分、系统是否安全或发布是否可行。Mermaid 结构检查不等于渲染验证；自动化测试和 CI 也不等于独立审查。当前实际覆盖范围以 [VALIDATION.md](VALIDATION.md) 为准，不把历史结果冒充当前结果。

## 许可证

项目所有者已确认采用 [MIT License](LICENSE)。模板中的状态和示例不是任何真实项目的验收结论。
