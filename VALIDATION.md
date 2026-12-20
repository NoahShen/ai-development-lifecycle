# 验证记录：AI Development Lifecycle

## 当前结论与边界

- 当前状态：**文档候选版本**。
- 本轮优先事项：文档完整性、项目名统一、仓库整理和首次 GitHub 推送；校验器增强与测试扩充按所有者要求暂缓。
- 本轮实际完成：35 份 Markdown 的文档级检查，12 张 Mermaid 图的真实浏览器解析与渲染。
- 本轮未完成：当前版本完整自动化测试、当前版本初始化深度验证、独立 Reviewer 审查、各类项目实战有效性。
- 不得推断：文档检查或 CI 通过不等于独立审查通过；历史测试通过不等于当前版本测试通过。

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

## 4. 自动化测试：NOT_RUN（当前版本）

按所有者最新要求，本轮先完成文档和 GitHub 推送，未在当前最终文档基线上重新运行：

```bash
python3 -m unittest discover -s tests -v
```

因此本文件不声称当前版本 14 项或任何数量的测试已经通过。首次推送后的 GitHub Actions 结果单独核对，不能用其代替独立审查。

## 5. 真实运行与工作区初始化：NOT_RUN（当前版本）

本轮未重新执行当前版本的临时工作区初始化和初始化后校验。新增模板、目录和路径需要后续实际运行验证，不能仅因文件存在就宣称初始化成功。

## 6. 目标环境验证：NOT_RUN（首次推送前）

- GitHub 远端 SSH 只读探测：已执行 `git ls-remote git@github.com:NoahShen/ai-development-lifecycle.git`，退出码 0，无远端引用输出；这只证明当时可访问空仓库。
- GitHub Actions：首次推送前尚未运行，结果待核对。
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

1. 当前版本的完整自动化测试、临时工作区初始化和初始化后校验。
2. 校验器是否需要落实任务完成与独立审查字段的确定性检查；未实现前不得声称脚本已强制这些门禁。
3. 首次及后续 GitHub Actions 的真实运行结果和对应 commit SHA。
4. 未参与实现的 Reviewer 完整审查，以及 P0/P1 修复后的定向复核。
5. 至少一个真实项目中的裁剪有效性、Agent 可执行性和发布运维衔接。
