# 验证记录：AI Development Lifecycle

## 当前结论与边界

- 当前状态：**文档候选版本**。
- 本轮优先事项：文档完整性、项目名统一、仓库整理和首次 GitHub 推送；校验器增强与测试扩充按所有者要求暂缓。
- 本轮实际完成：35 份 Markdown 的文档级检查，12 张 Mermaid 图的真实浏览器解析与渲染，以及首次 GitHub Actions 中的单元测试和工作区初始化冒烟。
- 本轮未完成：当前版本本机完整测试复跑、更深入的工作区场景验证、独立 Reviewer 审查、各类项目实战有效性。
- 不得推断：文档检查或 CI 通过不等于独立审查通过；历史测试结果不能替代当前版本的实际 CI 结果。

## 1. 文档检查：PASSED_LOCAL

执行时间：2026-12-20（CST，UTC+08:00）。

执行方式：Hermes `execute_code`，使用 Python 标准库只读扫描当前工作区。检查规则包括：

- Markdown 相对链接是否存在、是否越出仓库或使用机器绝对链接。
- `SKILL.md` frontmatter 是否从字节 0 开始、是否闭合，必需字段和项目名是否正确，描述是否不超过 60 字符。
- Mermaid 围栏是否闭合、图类型头是否受支持。
- 文本中是否残留旧 Skill 项目名、旧显示名或已归档旧协作规范名称。

真实输出：

```text
Markdown files: 35
Mermaid graphs: 12
Legacy-name findings: 0
Errors: 0
Graph manifest SHA256: 4377b3a9b27fea901363d82db41dc07a947d68f46f0052a88ad9dca86a55a0cb
退出码：0
```

限制：这属于文档结构与引用检查，不证明业务语义、流程正确性或脚本行为。

## 2. Mermaid 真实浏览器验证：PASSED_LOCAL

执行方式：Hermes `browser_exec`，在真实浏览器空白页加载 `https://cdn.jsdelivr.net/npm/mermaid@11.4.1/dist/mermaid.min.js`，逐图执行 `mermaid.parse` 和 `mermaid.render`，并检查 SVG 存在、viewBox 宽高为正和文本非空。

真实输出：

```text
Library: {'loaded': True, 'type': 'object'}
Rendered count: 12
Summary: 12/12 parsed and rendered; failures=0
退出码：0
```

覆盖来源：

- `SKILL.md`：1 张。
- `references/02-discovery-and-design.md`：1 张。
- `references/04-increments-implementation-review.md`：1 张。
- `references/06-ci-cd-release-operations.md`：1 张。
- `templates/`：8 张，覆盖用例、架构、模块、Entity、表、发布和恢复路径。

限制：实际解析和渲染通过不证明布局美观、连线语义、失败出口或业务流程已经由独立 Reviewer 确认。

## 3. 静态检查：NOT_RUN（当前版本完整范围）

本轮未单独执行当前版本的 Python 编译、lint 或类型检查。文档 frontmatter 与 JSON 编辑时的工具语法检查不能扩大解释为整个工具包静态检查通过。

## 4. 自动化测试：PASSED_TARGET（首次 CI）；NOT_RUN（本机当前版本）

按所有者最新要求，本轮先完成文档和 GitHub 推送，未在当前最终文档基线上单独进行本机复跑。首次推送后的 GitHub Actions 已实际执行：

```bash
python3 -m unittest discover -s tests -v
```

真实 API 结果：运行 `50613408616`、commit `7f47706e251429f9dc331a4dc9bd8fce9d2819f6`，`Run unit tests` 步骤为 `completed / success`，因此该命令在此次 CI 中以退出码 0 完成。原始日志下载返回 HTTP 403，未能读取测试数量，故不声称当前版本具体为 14 项或其他数量。CI 结果不能代替独立审查。

## 5. 真实运行与工作区初始化：PASSED_TARGET（首次 CI 冒烟）

GitHub Actions 运行 `50613408616` 的 `Check generated workspace` 步骤为 `completed / success`。该步骤实际执行工作流中的：

```bash
python3 scripts/init_workspace.py "$RUNNER_TEMP/ai-development-lifecycle-smoke"
python3 "$RUNNER_TEMP/ai-development-lifecycle-smoke/scripts/validate_workspace.py" "$RUNNER_TEMP/ai-development-lifecycle-smoke"
```

这证明首次提交中的非覆盖初始化和初始化后结构校验在 GitHub Ubuntu runner 上完成。原始日志下载返回 HTTP 403，未读取生成文件数或 Markdown/Mermaid 数量；本机当前版本未单独复跑，更深入的场景仍待验证。

## 6. 目标环境验证：PASSED_TARGET（首次 GitHub Actions）

- GitHub 远端 SSH 推送前探测：`git ls-remote` 退出码 0，当时无远端引用；推送后本地与远端 `main` 均为 `7f47706e251429f9dc331a4dc9bd8fce9d2819f6`。
- GitHub Actions 运行：`50613408616`，名称 `validate`，状态 `completed`，结论 `success`，对应上述 commit。
- 运行链接：https://github.com/NoahShen/ai-development-lifecycle/actions/runs/50613408616
- Job：`156174692417 / unit-tests`，结论 `success`。
- 已逐步核对成功：`Run unit tests`、`Check generated workspace`、`Check whitespace errors`。
- 限制：原始日志下载为 HTTP 403，未读取各步骤完整 stdout；后续提交需要核对其自身 CI 运行。
- 各类目标 Agent 产品中的 Skill 加载：未验证。
- macOS / Windows：未验证。

## 7. 独立审查：NOT_RUN / BLOCKED_UNAVAILABLE

未参与实现的 Reviewer 尚未审查当前最终 Diff。此前尝试通过 Hermes CLI 调用独立 Reviewer 时受参数、模型配置和超时影响，未形成有效审查结论；本轮没有把这些失败或实现者自检写成独立审查通过。

当前候选版本应由其他 Agent 按 [REVIEW_HANDOFF.md](REVIEW_HANDOFF.md) 审查，重点包括实际文档 Diff、规格一致性、模板可执行性、脚本与文档声明一致性、测试有效性和证据边界。

## 历史验证：仅属于此前快照

以下结果来自本轮大幅修改前的本地规范包，保留用于追溯，**不作为当前版本通过证据**：

```text
命令：python3 -m unittest discover -s tests -v
退出码：0
结果：14 项测试全部通过。

命令：python3 scripts/init_workspace.py <scratch>/ai-lifecycle-demo
退出码：0
结果：生成 21 个文件、12 组目录。

命令：python3 <scratch>/ai-lifecycle-demo/scripts/validate_workspace.py <scratch>/ai-lifecycle-demo
退出码：0
结果：19 份 Markdown、7 张 Mermaid 图，工作区结构与证据边界检查通过。

浏览器：Mermaid 11.4.1
结果：此前 11 张图使用 mermaid.parse 全部通过。
```

此前快照修复过 Mermaid 图类型白名单、JSON 特殊字符项目名和缺配置扫描计数问题。上述历史结果与本轮 35 份 Markdown、12 张图的文档检查分开记录。

## 后续必须验证

1. 当前版本的本机完整测试复跑，以及更多临时工作区场景和冲突/失败路径验证。
2. 校验器是否需要落实任务完成与独立审查字段的确定性检查；未实现前不得声称脚本已强制这些门禁。
3. 后续 GitHub Actions 的真实运行结果和对应 commit SHA；本次记录只覆盖运行 `50613408616`。
4. 未参与实现的 Reviewer 完整审查，以及 P0/P1 修复后的定向复核。
5. 至少一个真实项目中的裁剪有效性、Agent 可执行性和发布运维衔接。
