# Mo.s-Skill

维护个人跨宿主工程工作流与 `Matre`（原 `MAT`）编排职责方法：十二个个人原创版（无后缀）、三个个人通用改写（`-mos`）、六个编排职责专版（`-mat`），共二十一个 Skill。

核心目标不是堆砌更多 Skill，而是遇到真实工程问题时能命中唯一主入口、知道何时转交、知道何时停下。把方案挑刺、决定同步、期次建档、证据判读、调查、实施、独立双审与版本提交显式拆开，**不把方法可调用当作动作已获授权**。领域术语见 [GLOSSARY.md](<GLOSSARY.md>)，三后缀血统、期次立项与双审分治及事前拆票独审与受控规格收敛取舍见 [ADR-0001](<docs/adr/0001-three-suffix-lineage-and-matre-boundary.md>)、[ADR-0002](<docs/adr/0002-phase-kickoff-and-dual-review-split.md>) 与 [ADR-0003](<docs/adr/0003-embedded-ticket-review-and-gated-spec-writeback.md>)。

## 个人原创工作流（`own`）

「调用」列表示触发策略：**自动**可由模型按任务意图匹配调用；**仅手动**带 `disable-model-invocation: true`（及 `agents/openai.yaml` 的 `policy.allow_implicit_invocation: false`），仅在你显式点名或运行斜杠命令时启动，其他 Skill 也不会隐式串联它们。

| 你现在的问题 | 使用的 Skill | 主要交付物 | 调用 |
| --- | --- | --- | :---: |
| 从真实仓库建立本地化文档治理骨架和 Agent 工作流 | [repository-docs-bootstrap](<skills/repository-docs-bootstrap/SKILL.md>) | 文档分类、唯一主来源映射、入口文件和初始化记录 | 仅手动 |
| 复杂交互拿不准，想先做原型体验再定规则 | [interaction-prototype-to-spec](<skills/interaction-prototype-to-spec/SKILL.md>) | 原型体验结论与已确认交互契约 | 仅手动 |
| 方案、架构或立项已成型，想做魏征式逆向挑刺与伪需求筛查 | [remonstrate](<skills/remonstrate/SKILL.md>) | 结构性死穴推演、阿姆达尔总账质询与攻防裁定 | 自动 |
| 把已确认的需求和决定落成规格，并同步术语、ADR 与规划（暂不拆票排期） | [decision-to-spec](<skills/decision-to-spec/SKILL.md>) | 经 `to-spec` 综合的规格、实质取舍 ADR 与主来源更新 | 自动 |
| 开启新一期立项建档、做事前拆票独审或按实际授权生成启动 Goal（同步正式文档 → 开发规划 → `000` 期次总览 → 子票 → 拆票独审 → 启动 Goal） | [phase-kickoff](<skills/phase-kickoff/SKILL.md>) | 开发规划、`000` 总览票、子票、非作者拆票独审结论与按授权裁剪的 6–7 段启动 Goal | 自动 |
| 一处改动怎么验证才算过、证据够不够格 | [evidence-based-validation](<skills/evidence-based-validation/SKILL.md>) | 由轻到重的五字段单改动验证卡与未证实边界 | 自动 |
| 一个阶段、版本或里程碑是否达到交付标准 | [phase-acceptance](<skills/phase-acceptance/SKILL.md>) | 绑定固定候选的验收总状态、双审闭合核验、待人工与结项收尾项 | 自动 |
| 文档迁移或改名后是否有断链、过期规则与状态漂移 | [docs-integrity-audit](<skills/docs-integrity-audit/SKILL.md>) | 文档完整性审计结论与获准机械修复记录 | 自动 |
| 需要给独立 Agent 编写有边界的外包调查委托 | [research-brief](<skills/research-brief/SKILL.md>) | 独立可执行的调研任务书与接收标准 | 自动 |
| 准备记录版本改动，确认后写入双日志、提交或推送 | [changelog-writer](<skills/changelog-writer/SKILL.md>) | 同源 `CHANGELOG.md`／`CHANGELOG.txt` 与经确认的 Git 动作 | 自动 |
| 一组 Skill 更新后，核对真实触发条件与转交关系 | [skill-workflow-visualizer](<skills/skill-workflow-visualizer/SKILL.md>) | 选择表、Mermaid 工作流图与配置冲突清单 | 仅手动 |
| 精简、重编排 Skill 工作流、审计前 40 行红线或评估新候选 | [skill-workflow-orchestrator](<skills/skill-workflow-orchestrator/SKILL.md>) | 主入口收敛、红线审计、门禁升格与新 Skill 评估方案 | 仅手动 |

## Mo’s 通用改写（`-mos`）

| Skill | 用途与边界 | 调用 |
|---|---|---|
| [code-review-mos](<skills/code-review-mos/SKILL.md>) | 面向个人与 `/goal` 主会话的独立收尾双审：拉起全新上下文非作者五项代码契约整审子代理＋按需亲自读原图视觉审阅子代理（默认继承主力模型，返修交原审阅会话复核防抽卡） | 按审查意图 |
| [research-mos](<skills/research-mos/SKILL.md>) | 当前会话主责第一手来源取证与逐结论引用；有资格的主负责人可按需调一层辅助，不强制先转派 | 按研究意图 |
| [discernment-nudge-mos](<skills/discernment-nudge-mos/SKILL.md>) | 给出可行动建议／估算后按对话语言追加 2–3 个可原样追问的核对短问题，同一对话最多一次，九类排除场景静默跳过 | 按条件判断 |

## Matre 编排职责专版（`-mat`）

下列六个 `-mat` 专版面向 `Matre`（由初代封仓工程 `MAT` 演进的模块化软件工程编排底座），仅按角色职责裁剪分发，**不整体装入个人全局目录**：

| Skill | 适用角色／触发 | 主要交付与硬边界 |
|---|---|---|
| [to-tickets-mat](<skills/to-tickets-mat/SKILL.md>) | 主管在有效目标／建票授权内按需使用 | 工作票拆分、并行互斥写域、确定性分支槽位（`mat/<ticket-id>-<short-slug>`）与真实依赖；不派工、不跑 Git |
| [implement-mat](<skills/implement-mat/SKILL.md>) | 开发主执行／辅助接到有效任务后使用 | 写前基线冒烟自检、兄弟目录 Worktree 优先实施、冻结验收清单勾选与完成／挂起交回；不自行提交 |
| [review-mat](<skills/review-mat/SKILL.md>) | 主管、开发、调查自查；非作者独审提交正式意见 | 双源基线规范锁定、Worktree／快照绑定、反特判与亲自读图视觉门禁、反软化放行铁律 |
| [handoff-mat](<skills/handoff-mat/SKILL.md>) | 五角色在明确跨会话交接安排下使用 | 含代码工作区基线健康度（`Clean`／`Broken`）与最小冒烟命令的交接正文及受管保存；不自动接管或改状态 |
| [hunt-mat](<skills/hunt-mat/SKILL.md>) | 开发、调查、审阅在本职范围排错 | 秒级最小复现捕获原症状、根因验证与分层回归；不带 Git 权限，不覆盖个人 Waza `hunt` |
| [changelog-writer-mat](<skills/changelog-writer-mat/SKILL.md>) | 提交员接正式批次、主管答复或跟踪推送结果 | `git merge-tree` 静默预合并冲突探测、主管单一审阅、跨仓批次串行与逐路径提交回传 |

> **运行时与验证边界**：Skill 正文与 frontmatter 只表达判断流程与行为红线（全仓所有 `SKILL.md` 核心禁区与停止条件均前置在前 40 行内防压缩截断），**不提供运行时权限隔离**。`Matre` 角色鉴权、业务工具与拦截钩子需在接入底座后单独验证；`evals/` 是评测场景库而非端到端运行通过记录。

## 共同工程原则

- **从最直接的问题切入**：上表不是强制串行流水线。跑一条指定测试命令不写验证卡，单处改动不做阶段验收，方向空白时不启动逆向挑刺，任务书交付后不原地等派发。
- **严格区分事实、推断与决定**：Git 差异、运行证据、调研发现与用户确认不得互相冒充；本机单测、离屏／mock 与真机／生产环境能证明的边界严格分离。
- **确认关口显式保留**：产品取舍与原型体验由用户拍板；文档同步与 Git 写操作遵循有效授权（已有同范围有效批准直接复用，不机械重问）；编排内主管放行不替代工作仓库要求的人类确认。
- **唯一主来源与按需转交**：每条现行规则只维护一个主来源。`decision-to-spec` 读取并执行真实上游 `to-spec` 综合完整规格（不在本仓维护第二套规格模板），默认落地本地文档；其他执行能力按需搭配项目可用上游。

## 安装与四种使用范围

每个 Skill 目录是独立分发单元（入口为 `skills/<name>/SKILL.md`）。日常安装复制**使用版**（`SKILL.md`、正文实际引用的 `references/` 及随包许可／`UPSTREAM.md`／可选 `agents/openai.yaml`），不复制 `evals/`；详细说明见 [安装与更新](<docs/安装与更新.md>)。

| 范围 | 清单构成 | 入口 |
|---|---|---|
| `own` | 12 个个人原创版（无后缀） | [核心集说明](<docs/分层清单.md#own>) |
| `recommended` | 本仓库 14 项（`own` 12＋`research-mos` 1＋`code-review-mos` 1）＋上游 31 项，共 **45** 项 | [manifests/recommended.json](<manifests/recommended.json>) |
| `all` | `own` 12 项＋保留上游精选 52 项，共 **64** 项（保留上游原 `research`／`code-review`，非推荐档严格超集） | [manifests/all-used.json](<manifests/all-used.json>) |
| `For MAT` | 面向 `Matre` 的 28 项类型基础＋5 项手动专题，共 **33** 项（按角色分配，不整包挂单会话） | [分层清单](<docs/分层清单.md#for-mat>)、[manifests/for-mat.json](<manifests/for-mat.json>) |

## 仓库机械自检与隔离行为评测

1. **全仓结构与链接自检**（纯 Python 标准库，零网络与外部依赖）：

```powershell
python -B scripts/check_repo.py
```

一键核验三后缀命名、frontmatter 与 `evals.json` 一致性、21 个 `SKILL.md` 前 40 行红线闭合、改写包 `UPSTREAM.md`／许可证齐全、三份 `manifests/*.json` 对账与路径，以及全仓现行 Markdown 零断链与防流水播报。

2. **隔离 Git 夹具行为评测**（[scripts/workflow_eval.py](<scripts/workflow_eval.py>) 在系统临时目录建仓，不触碰本仓与本机安装目录）：

```powershell
python -B scripts/workflow_eval.py prepare ticket-checklist-freeze
# 将生成的 request.md 与对应 SKILL.md 交给全新上下文 Agent 执行后核验副作用：
python -B scripts/workflow_eval.py verify <返回的root路径>
```

内置 10 个场景：`optional-followup`、`required-device`、`missing-required-review`（阶段验收），`custom-exit-code`（文档审计），`approved-unchanged`、`approved-changed`（双日志提交），`decision-scope`、`spec-entry`（决策到规格，需传 `--upstream-skill` 指向真实 `to-spec/SKILL.md`），`reuse-evidence`（单改动验证），以及 `ticket-checklist-freeze`（`in-progress` 票据验收清单冻结防篡改与回归测试旧败新过断言）；另提供 `python -B scripts/workflow_eval.py check-dag <issues目录>` 静态核验本地票据依赖无环、无幽灵引用与可领取就绪队列。只读夹具未运行模型时产物检查亦为真，须结合工具调用与回答语义共同判定；描述辨别力模拟见 [evals/activation.json](<evals/activation.json>)，历史实测记录见 [2026-10-22 正文精修评测](<evals/results/2026-10-22-正文精修评测.md>)。

## 许可

十二个个人原创版与 `changelog-writer-mat` 采用 [MIT](<LICENSE>)；其余七个 MIT 上游改写包与 `discernment-nudge-mos`（Apache-2.0）分别保留原版权与完整许可证，单独分发要求见 [来源与许可](<docs/来源与许可.md>)。
