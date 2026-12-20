# 项目开发协作规范

- 状态：DRAFT / CANDIDATE / BASELINE
- 项目负责人：
- 生效日期：

## 1. 通用流程权威

本项目采用 `ai-development-lifecycle` Skill 的 `references/04-increments-implementation-review.md` 作为 Principal / Worker / Reviewer 开发实现链的通用权威。本文件只记录项目具体配置与裁剪，不复制整套规则；冲突时先报告并修订权威出处。

项目任务使用 `docs/templates/task-contract.md`；Worker 按需使用 `docs/templates/worker-assignment.md`；实现交付、独立审查和里程碑验收分别使用对应模板。

## 2. 项目基线与分支

- 起始代码基线：
- 主干与集成分支：
- 任务分支/工作区命名：
- 提交与合并方式：
- 最终候选 Diff 的生成方式：
- 跨会话检查点位置（仅需要恢复时）：

## 3. 角色来源与独立性

- Principal：
- Reviewer 来源及隔离上下文：
- Integration Reviewer（适用时）：
- 需要 Owner 人工验收的范围：
- 无法提供独立 Reviewer 时的升级联系人：

所有实际行为开发任务都需要独立 Task Review。多个任务形成跨模块业务流程或系统功能时，另行完成独立 Integration Review。缺失时任务状态为 `BLOCKED`、独立审查状态为 `BLOCKED_UNAVAILABLE`，不能进入 `DONE`、里程碑完成或发布；自审、CI 和测试均不能替代。

## 4. Worker 裁剪

默认由 Principal 直接开发。只有独立接口、文件写集、独立验收和正向并行收益全部明确时才创建 Worker；项目公共代码、跨模块逻辑和整合始终由 Principal 负责。

- 本项目的共享文件/公共契约：
- 禁止并行修改的区域：

## 5. 确定性检查

在最终候选基线、提交 Reviewer 前实际运行：

```bash
# 项目确认的静态检查、测试、构建和运行命令
```

证据保存到 `docs/validation/`，独立审查保存到 `docs/reviews/`；`docs/examples/` 永不作为真实证据。

## 6. 风险与审查强度

- 高风险模块或行为：
- Reviewer 必须独立重跑的测试/最小复现：
- Integration Review 的触发条件与整合范围：
- 项目 P0/P1 的具体影响口径：

Reviewer 先读上游设计、任务契约和实际 Diff 形成独立初审，再读实现交付说明、验证证据和已知问题完成核对。两个阶段属于同一次完整审查；修复后只定向复核增量、原 P0/P1 和直接受影响行为。

## 7. 里程碑与发布衔接

里程碑必须锚定最终代码基线。多个任务形成跨模块业务流程或系统功能时，先完成独立 Integration Review，再由 Principal 向 Owner 发送代码验收说明，并链接 `docs/milestones/`、验收矩阵、构建产物、CI 运行、发布记录和运行手册。任何缺失项明确标为未验证或阻塞，不由 Agent 自行放行。
