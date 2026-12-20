# AGENTS.md

## 项目目的与当前阶段

${PROJECT_NAME} 当前处于项目构思阶段。先建立项目一页纸，再按核心用例、架构与模块、模块详细设计、Entity、表设计推进。未经确认不得把候选方案写成基线。

任何“已验证、测试通过、已部署或已完成”声明都必须有实际执行证据。

## 权威资料阅读顺序

1. `docs/01-project-one-pager.md`。
2. `docs/design/01-core-use-cases.md`。
3. `docs/design/02-architecture-and-modules.md`。
4. `docs/design/modules/` 中与任务相关的模块设计。
5. `docs/design/04-domain-entities.md` 与 `docs/design/05-database-schema.md`。
6. `docs/adr/` 中相关技术决策。
7. 开发任务另读 `docs/development-collaboration.md` 和对应任务契约。

尚未建立的文档属于后续产物，不得从本列表推断其已存在。当前有效清单由项目负责人随阶段维护。

## 目录职责

- `docs/design/`：当前有效设计；讨论稿须标状态。
- `docs/adr/`：重要技术取舍与复议条件。
- `docs/tasks/`：实现任务契约、基线、分支和状态。
- `docs/reviews/`：实际独立审查证据，不放实现者自审。
- `docs/milestones/`：里程碑代码验收说明与交付链接。
- `docs/validation/`：真实验证记录，含实际命令、退出码和环境。
- `docs/examples/`：教学模拟，禁止用于验收或发布。
- `docs/release/`：发布与回滚/向前修复记录。
- `docs/operations/`：运行手册、恢复和事故记录。
- `docs/templates/`：可复用模板。
- `src/`、`tests/`、`scripts/`：实现与确定性检查。

## Agent 协作入口

开发协作只以 `docs/development-collaboration.md` 为项目入口，该文件指向通用实现与审查流程并记录项目裁剪。本文件不复制整套 Principal/Worker/Reviewer 规则。

任何开发任务不得根据 Agent 自我声明验收，不得静默扩大范围；无法独立审查时按项目协作规范阻塞并升级人工。

## 工程约束

- 项目事实放设计文档，流程放 Skill，确定性规则放代码、测试或脚本。
- 架构、流程、状态、Entity、表和发布恢复路径使用 Mermaid；改规则同步改图。
- 不提交密钥、真实敏感数据、本地环境文件或机器绝对路径。
- 命令未配置、没有测试、执行失败或未运行时，必须如实报告。

## 常用命令

项目工具链尚未配置。配置后在此写实际命令，并先执行验证，不写虚假通过结论。

```bash
python3 scripts/validate_workspace.py .
```

## 单任务完成标准

- 任务契约、起始/最终代码基线和允许修改范围清楚。
- 实现与上游设计一致，图和文档已同步。
- 最终候选 Diff 的适用确定性检查实际通过。
- 独立 Reviewer 审查通过，无未解决 P0/P1；无独立审查时不得标为完成。
- 必要整合验证完成，交付说明区分实际结果、未验证事项和遗留风险。
- 里程碑另按项目协作规范连接代码验收说明、验收矩阵、产物、CI、发布和运行手册。
