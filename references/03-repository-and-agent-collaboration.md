# 仓库与 Agent 协作规范

模板：[AGENTS.md](../templates/AGENTS.template.md)、[项目协作规范](../templates/development-collaboration.md)、[ADR](../templates/adr.md)、[任务契约](../templates/task-contract.md)、[Worker 委派单](../templates/worker-assignment.md)、[实现交付包](../templates/implementation-handoff.md)、[审查证据](../templates/review-evidence.md)。

## 1. 推荐目录

```text
AGENTS.md
README.md
engineering-workspace.json
docs/
  01-project-one-pager.md
  development-collaboration.md
  design/
    01-core-use-cases.md
    02-architecture-and-modules.md
    modules/
    04-domain-entities.md
    05-database-schema.md
  adr/
  tasks/
  reviews/
  milestones/
  validation/
  examples/
  release/
  operations/
  templates/
src/
tests/
skills/
scripts/
```

- `docs/tasks/` 保存任务契约、代码基线、分支/整合和状态。
- `docs/reviews/` 只保存实际独立审查证据，不放实现者自审。
- `docs/milestones/` 保存最终代码验收说明及到验收、构建、CI、发布和运行手册的链接。
- `docs/validation/` 只放真实执行结果；`docs/examples/` 只放明确标注的教学模拟，永远不参与验收和发布。

## 2. AGENTS.md 只作为入口

保持精简，至少包含：

- 项目目的、当前阶段和首版非目标。
- 权威文档阅读顺序与活跃文档索引。
- 目录职责、必须加载的项目 Skills 及触发条件。
- 不得越过的业务与安全边界。
- 实际可用的安装、静态检查、测试和运行命令。
- 指向 `docs/development-collaboration.md` 的协作入口和单任务完成标准。
- 未验证事项报告要求。

跨项目 `AGENTS.md` 不复制整套 Principal/Worker/Reviewer 规则、设计正文或通用模板。项目协作规范引用本 Skill 的[实现与审查流程](04-increments-implementation-review.md)，只补充项目分支策略、Reviewer 来源、工具命令和风险裁剪；冲突时先修订权威出处。

不要写机器绝对路径，不要列尚未配置的“通过命令”。规则变更后同步搜索旧路径、旧阶段和旧项目名。

## 3. 角色提示词与项目上下文

可复用系统提示词：

- [Principal](../templates/principal-system-prompt.md)：唯一开发负责人，默认直接开发，负责整合和交付。
- [Worker](../templates/worker-system-prompt.md)：按需创建，只完成独立委派单元，不创建下级 Agent。
- [Reviewer](../templates/reviewer-system-prompt.md)：未参与实现，先独立初审设计与实际 Diff，再核对实现者证据；按风险承担 Task Review 或 Integration Review。

提示词不包含项目名、任务实例、机器路径或 commit 占位。项目设计、代码基线、文件边界、验收和命令由任务契约或 Worker 委派单注入。流程权威只有[增量、实现与独立审查规范](04-increments-implementation-review.md)，不要在多个项目文件中各写一份。

## 4. 项目 Skills 的选择

只有流程会重复出现且需要稳定执行时才建 Skill。常见两个足够：

- 规格同步：决定变更后更新权威出处、引用、图、任务和验收。
- 领域验证：修改业务规则时检查不变量、异常路径和真实证据。

每个 Skill 写清触发条件、前置阅读、步骤、完成条件和常见误判。复杂确定性逻辑放脚本，不让模型每次重写解析器。

## 5. 工具链基线

- 依赖锁定、统一运行时版本和可重复安装。
- 格式化/lint、类型或编译检查、测试、构建命令。
- 数据库项目加入迁移、约束、并发和备份验证。
- 文档项目加入链接、Mermaid 结构和活跃引用检查。
- 密钥、真实客户数据和本地环境文件不得入库。

配置后实际执行。没有测试时测试命令的非零退出必须如实记录；只有空包时 lint 通过不代表业务正确。确定性检查在最终候选基线上先于独立审查运行。

## 6. 角色交接物

Principal 的输入不是一句需求，而是目标、上游设计、代码基线、工具和风险约束；输出是任务契约、实际候选 Diff、确定性检查、实现交付包、整合结果和里程碑代码验收说明。

创建 Worker 前必须填写独立接口、允许写文件、只读/禁写边界、验收、验证、交付形式和并行收益判断。Worker 只向 Principal 交接，不直接找 Reviewer。

任务可以跨会话执行；需要恢复时保存检查点，并重新核对契约、Git 状态、实际 Diff、相关设计和验证证据。检查点不能替代代码、测试、正式交付和审查记录。

Reviewer 的审查包按顺序交付：

1. **独立初审材料**：任务契约、上游设计、验收条件、起始/最终基线和实际 Diff；此时不提供实现交付说明、实现决策和已知问题清单。
2. **证据核对材料**：实现交付包、测试报告与实际执行结果、必要决策、已知问题和限制；用于核对初审并形成正式结论。

Principal 在交付时提示的风险不能限定审查范围。多个任务形成跨模块业务流程或系统功能时，另行安排 Integration Review。

没有独立 Reviewer 时，任务按规范标记阻塞并升级人工；任何 Agent 不得用自我审查补齐形式字段。

## 7. 新 Agent 接续测试

换一个不了解历史的 Agent，只读仓库，应能回答：

1. 当前处于哪个阶段，哪些文档是权威？
2. 本任务允许改什么，不能改什么，起始基线是什么？
3. 该加载哪个 Skill，运行哪些命令？
4. Principal 是否直接开发；若用 Worker，接口、文件写集和并行收益在哪里？
5. 谁是独立 Reviewer，审查哪个最终 Diff，证据在哪里？
6. 怎样算完成，哪些证据不能伪造，里程碑怎样连接发布和运维？

答不出来先修仓库入口和交接物，不要靠聊天上下文补规则。
