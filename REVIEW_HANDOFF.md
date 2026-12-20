# 独立审查交接

## 审查对象与状态

- 项目：`ai-development-lifecycle`。
- 审查目标：`main` 分支当前 HEAD；Reviewer 开始时记录实际 commit SHA 和最终 Diff。
- 当前状态：文档候选，**独立审查未完成**。
- 实现者：Principal（Hermes Agent）整理；Noah Shen 确认项目名、MIT 许可证和 Git 提交邮箱。
- 不得推断：文档齐全不等于流程已在真实项目验证；测试或 CI 通过不等于 Reviewer 通过。

## 推荐阅读顺序

1. [README.md](README.md) 与 [SKILL.md](SKILL.md)：目标、生命周期和阶段门禁。
2. [references/01-lifecycle-and-governance.md](references/01-lifecycle-and-governance.md)：状态、证据与风险裁剪。
3. [references/02-discovery-and-design.md](references/02-discovery-and-design.md)：目标到表设计是否完整。
4. [references/03-repository-and-agent-collaboration.md](references/03-repository-and-agent-collaboration.md)：仓库入口、单一权威和交接物。
5. [references/04-increments-implementation-review.md](references/04-increments-implementation-review.md)：重点完整审查开发实现链。
6. 三份角色提示词与任务、Worker 委派、实现交付、审查证据模板。
7. [references/05-quality-security-acceptance.md](references/05-quality-security-acceptance.md) 至 `references/08`：里程碑、发布、运维、事故、退役与裁剪。
8. [VALIDATION.md](VALIDATION.md)：核对真实证据与声明是否一致。

## 重点反驳的假设

1. 是否存在“设计完成直接跳发布”或“实现者自测后直接进入 DONE”的路径。
2. Principal 是否默认直接开发，且输入、实施、检查、交付和整合都有可检查交接物。
3. Worker 是否只有在独立接口、文件写集、独立验收和正向并行收益全部明确时才创建；是否可能绕开 Principal 或 Reviewer。
4. Reviewer 是否真正独立，是否先读设计、契约和实际 Diff 形成独立初审，再读实现者交付说明与证据完成核对，而不是先被总结限定范围。
5. 是否区分 Task Review 与适用的 Integration Review；多个任务分别通过是否仍可能遗漏整合后的接口、数据流、状态或组合异常。
6. 无独立 Reviewer 时是否始终阻塞，不得由小项目、CI、人工默认或自我审查放行。
7. 是否默认一次完整审查，P0/P1 修复后只定向复核，同时覆盖直接受影响行为。
8. 里程碑是否包含最终代码、核心用例、关键代码、纯代码执行逻辑、真实证据和未验证范围，并连接验收矩阵、产物、CI、发布和运行手册。
9. 发布与恢复图是否区分代码回滚、配置回退和数据恢复；事故与退役是否有实际出口。
10. 角色提示词、任务模板和正文是否互相矛盾或形成多个权威出处。
11. 是否误用了 MiniStock 业务规则或已归档的旧协作流程；本仓库应保持项目无关。

## 文档与工具边界

- 本轮是开发协作规则修订；实际文档检查、测试、工作区验证和 CI 范围以 `VALIDATION.md` 为准，不预先宣称通过。
- `templates/` 中的状态、占位符和示例不是实际项目证据。
- Reviewer 应检查现有脚本与文档声明是否一致，但不得在审查未完成前自行宣布仓库通过。
- 真实验证结果只以 [VALIDATION.md](VALIDATION.md) 中区分清楚的本轮记录和实际 CI 运行依据为准。

## Reviewer 输出要求

使用 [templates/review-evidence.md](templates/review-evidence.md)，先记录未读实现交付说明时的独立初审，再记录证据核对后的修正与正式结论。给出 Task Review 或 Integration Review 层次、实际 commit/Diff、独立性、范围、测试有效性判断、P0/阻塞、P1/重要、P2/建议、实际验证和未验证范围。发现应包含位置、影响、证据和最小修复目标；不要以风格偏好制造问题。
