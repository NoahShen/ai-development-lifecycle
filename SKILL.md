---
name: ai-development-lifecycle
description: Use when taking software from idea through operations.
version: 0.1.0
author: Noah Shen (shenpeiqi), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-design, agent-collaboration, acceptance, devops]
    related_skills: []
---

# AI Development Lifecycle

用阶段门禁和证据链，把项目从目标、设计、Agent 协作开发推进到验收、发布、运行与退役。适用于新项目和影响边界的重要变更；不是文档模板清单，也不要求小项目照搬所有重量级流程。

## When to Use

- 构思新项目，需要判断该不该开发、怎样表达设计并交给 Coding Agent。
- 为现有项目补齐设计、任务契约、独立审查、验收、CI/CD 或运维规范。
- 进行会影响核心用例、模块边界、数据模型或上线风险的重要变更。

不直接用于：已有规范仓库中的一行 typo、明确的小修复；此时沿用仓库现有任务与审查流程即可。不得把行为变更包装成排版杂务以绕过独立审查。

## 不可妥协的规则

1. 先判断现有工具、人工流程或 Agent 是否已能解决问题，再决定是否开发软件。
2. 每类事实只有一个权威出处：`AGENTS.md` 是入口，设计文档是项目事实，Skill 是流程，代码/测试/CI 是确定性保证。
3. 设计按“核心用例 → 架构与模块 → 分模块详细设计 → 核心 Entity → 表设计”推进；下游不得偷偷补上游规则。
4. 技术验证用于消除设计风险，不冒充业务实现；失败试验必须保留并推动设计调整。
5. 架构、核心流程、状态变化、实体关系、表关系和发布恢复路径使用 Mermaid 图；修改规则必须同步改图。
6. Principal 默认直接开发；Worker 仅在接口、文件写集和验收可独立且并行确有收益时使用；Reviewer 必须独立于实现者。
7. 任务按业务边界、独立交付和验收能力拆分，不以单次会话为硬边界；跨会话依靠检查点、实际代码和验证证据恢复。每个任务先冻结契约、代码基线和审查单元，再建立分支或工作区。
8. 最终候选 Diff 先跑确定性检查。Reviewer 先独立初审设计和 Diff，再核对实现者证据，完成一次完整审查；P0/阻塞与 P1/重要发现修复后，只定向复核增量、原问题和直接受影响行为。多个任务形成跨模块业务流程时另做适用的 Integration Review，不以 Task Review 代替整体验收。
9. 无法提供独立 Reviewer 时，任务标记 `BLOCKED` 和 `BLOCKED_UNAVAILABLE` 并升级人工；自我审查不能冒充独立审查，也不能进入 `DONE` 或发布。
10. 只接受真实 Diff、实际命令、退出码和运行结果作为证据。`docs/examples/` 中的模拟材料永远不能用于验收或发布。
11. 文档检查、静态检查、自动化测试、真实运行、目标环境验证、生产验收和独立审查分层报告，不能相互替代。
12. 规范按风险裁剪；减少文档不能减少开发实现、独立审查、关键风险验证和真实证据。

## 生命周期总览

```mermaid
flowchart LR
    A["目标与项目一页纸"] --> B["核心用例"]
    B --> C["架构与模块划分"]
    C --> D["分模块详细设计"]
    D --> E["核心 Entity"]
    E --> F["表与持久化设计"]
    F --> G["仓库基线、增量与任务契约"]
    G --> H["分支/工作区与 Principal 实现"]
    H --> I["最终候选 Diff 的确定性检查"]
    I --> J1["Reviewer 独立初审：设计与 Diff"]
    J1 --> J2["证据核对与 Task Review"]
    J2 -->|通过| L["任务 DONE"]
    J2 -->|P0/P1 发现| K["修复并重跑适用检查"]
    K --> K2["Reviewer 定向复核"]
    K2 -->|通过| L
    J1 -. "无法独立审查" .-> X["BLOCKED_UNAVAILABLE：升级人工"]
    X -. "补齐独立审查" .-> J1
    L --> Q{"多任务形成跨模块业务流程？"}
    Q -->|是| IR["独立 Integration Review"]
    Q -->|否| M0["里程碑代码验收说明"]
    IR -->|通过| M0
    IR -->|P0/P1| K
    M0 --> M["可追溯构建产物与 CI/CD"]
    M --> N["发布、回滚或向前修复"]
    N --> O["运维、变更、事故与退役"]
    C -. "高风险假设" .-> T["技术验证"]
    D -. "实现机制" .-> T
    F -. "事务与恢复" .-> T
    T -. "证据反馈设计" .-> C
```

## Procedure

### 1. 确立目标与项目一页纸

写清真实用户、问题、现有替代方案、首版目标与非目标、可观察成功标准、约束、假设和主要风险。若不开发软件更合适，就停止。

产物：`docs/01-project-one-pager.md`。详见[目标与设计规范](references/02-discovery-and-design.md)。

### 2. 建立核心用例

用“调用方—目标—前置条件—正常流程—失败/重复/并发/恢复—验收结果”描述系统提供的服务。查询、结果查证和对账如果解决真实问题，也是一等用例。

产物：核心用例文档与用例关系、关键流程 Mermaid 图。门禁：不依赖内部表结构也能看懂服务价值。

### 3. 完成架构与模块划分

确定系统边界、模块职责和非职责、调用方向、写入权、事务协调者、共享能力、用例模块路径和增量顺序。公共服务只提供通用事实，调用方业务决定留在调用方。

产物：架构文档、模块图、用例路径图、ADR 和技术风险清单。门禁：每个写用例只有一个事务协调者，每类数据只有一个业务写入责任方。

### 4. 分模块详细设计

逐模块明确输入输出、接口和错误语义、正常与异常流程、事务、并发、恢复、与其他模块的协作、日志安全及验收场景。前端项目同时覆盖关键交互原型与可访问性；非 Web 项目替换为对应外部契约。

高风险假设在此设计前后做最小技术验证，结果回写设计。产物：`docs/design/modules/`。

### 5. 设计核心 Entity 与表

先确定 Entity 身份、属性、关系、生命周期、不变量和模块写入权，再映射为表、字段、主外键、唯一/检查约束、索引、迁移和备份要求。明确哪些不变量数据库不能独立保证，必须由事务、测试和对账补足。

产物：Entity 关系图、表 ER 图与约束清单。不得把“先查后写”当作唯一性保证。

### 6. 建立仓库基线、增量与任务契约

初始化目录、精简 `AGENTS.md`、项目协作规范、项目 Skills、工具链、ADR 和真实/模拟证据边界。按业务闭环组织增量；第一个工程增量尽早打通启动、测试、CI 和部署骨架。

只有当前增量所需上游设计已明确后才写实现任务契约。契约冻结目标、非目标、上游依据、起始代码基线、审查单元、允许修改范围、分支与集成方式、保持规则、验收场景、验证命令、必交证据和独立审查重点。

详见[仓库与 Agent 协作](references/03-repository-and-agent-collaboration.md)、[增量实现与审查](references/04-increments-implementation-review.md)。

### 7. 实施并交付真实候选变更

Principal 默认在契约授权的分支或工作区直接开发。只有并行收益明确时才按 Worker 委派单拆分；Principal 始终负责公共代码、跨模块逻辑、整合和最终交付。

实现者提交实际文件、提交或 Diff、验收映射和未验证项。Principal 整合 Worker 成果，形成供审查的最终候选代码基线，不能用完成总结代替代码。

### 8. 确定性检查、独立审查与定向复核

在最终候选基线上先运行测试、静态检查、构建、schema/约束校验和必要最小复现。随后由未参与实现、上下文隔离的 Reviewer 先阅读设计、契约和实际 Diff 形成独立初审，再读取实现交付说明、测试证据和已知问题完成核对。高风险任务还要独立重跑关键测试或最小复现；这两个阶段属于同一次完整审查。

P0/阻塞与 P1/重要发现必须解决；修复后重跑适用检查，Reviewer 只定向复核增量、原问题和直接受影响行为。没有独立 Reviewer 时按阻塞升级，不得自我批准。

详见[实现与审查](references/04-increments-implementation-review.md)及[实现交付包](templates/implementation-handoff.md)、[审查证据](templates/review-evidence.md)。

### 9. 开展质量、安全与里程碑验收

按风险组合静态检查、单元、契约、集成、端到端、并发、迁移、故障恢复、权限、供应链与敏感信息检查。建立“用例/规则 → 设计 → 实现 → 测试 → 证据 → 审查 → 发布”的追踪矩阵。

里程碑必须锚定最终代码基线。多个任务形成跨模块业务流程或系统功能时，先完成独立 Integration Review，再向 Owner 发送代码验收说明：核心工作、核心用例、主要文件和关键代码、纯代码执行逻辑、验证与审查证据、限制与未验证范围。同步连接验收矩阵、构建产物、CI 运行、发布记录和运行手册。

详见[质量、安全与验收](references/05-quality-security-acceptance.md)及[里程碑验收](templates/milestone-acceptance.md)。

### 10. 构建、发布并进入运行

CI 验证变更并构建能追溯源代码提交、依赖锁和摘要的产物；CI 不替代独立 Reviewer。发布前核对里程碑门禁、目标环境、迁移、备份和恢复方案，发布后验证实际版本、健康与核心链路。保存版本、配置、迁移、验证、回滚或向前修复决策。

详见[CI/CD、发布与运维](references/06-ci-cd-release-operations.md)。

### 11. 运维、变更、事故与退役

持续处理日志告警、备份恢复演练、依赖升级、事故复盘和需求变更。重要变更重新进入相应设计、任务、审查和验收阶段。退役明确停止写入、保留查询、数据导出/删除、任务与告警清理、密钥撤销和归档。

详见[证据、变更与事故管理](references/07-evidence-and-change-control.md)。

## Repository Tools

在新项目中初始化工作区：

```bash
python3 <本 Skill 目录>/scripts/init_workspace.py <目标项目目录>
```

校验工作区：

```bash
python3 <本 Skill 目录>/scripts/validate_workspace.py <目标项目目录>
```

验证本 Skill：

```bash
python3 -m unittest discover -s tests -v
```

工具只验证结构、引用、任务/审查字段和部分证据规则，不能判断业务设计是否正确，也不能替代 Mermaid 渲染、测试、独立审查或安全验收。

## Completion Criteria

只有同时满足以下条件，才能宣称当前阶段完成：

- 产物与阶段目标一致，权威索引和图已同步。
- 假设、已确认决定、候选方案和未验证事项分开标记。
- 所有适用检查已实际执行并记录真实结果。
- 每个开发任务都有独立 Task Review 通过证据；适用的 Integration Review 已完成；P0/P1 已关闭，P2 和遗留风险有明确处理。
- 里程碑代码验收说明、验收矩阵、最终代码、构建产物、CI、发布记录和运行手册可以互相追溯。
- 下游没有篡改上游规则，范围扩张已经过变更评审。
- 发布状态不等于运行状态；未部署、未恢复演练或未观测的部分明确保留。

## References

- [生命周期与治理原则](references/01-lifecycle-and-governance.md)
- [目标与设计规范](references/02-discovery-and-design.md)
- [仓库与 Agent 协作](references/03-repository-and-agent-collaboration.md)
- [增量、实现与独立审查](references/04-increments-implementation-review.md)
- [质量、安全与验收](references/05-quality-security-acceptance.md)
- [CI/CD、发布与运维](references/06-ci-cd-release-operations.md)
- [证据、变更与事故管理](references/07-evidence-and-change-control.md)
- [按项目类型裁剪](references/08-adaptation-by-project-type.md)
