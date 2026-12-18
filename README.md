# Mo.s-Skill

维护跨宿主个人工程工作流：十二个个人原创版（无后缀 `own`）与两个个人通用改写（`-mos`），共十四个高信噪比 Skill（九项自动触发、五项仅手动触发）。

核心目标不是堆砌更多 Skill，而是控制常驻携带税、命中唯一主入口、知道何时转交与何时停下。把方案挑刺、决定同步、期次建档／事前切片独审／在途补票、证据判读、调查、独立收尾双审与版本提交显式拆开，**不把方法可调用当作动作已获授权**。领域术语见 [GLOSSARY.md](<GLOSSARY.md>)，血统命名、期次立项、拆票独审、纯个人仓收敛与渐进体积门禁取舍见 [ADR-0001](<docs/adr/0001-three-suffix-lineage-and-matre-boundary.md>)、[ADR-0002](<docs/adr/0002-phase-kickoff-and-dual-review-split.md>)、[ADR-0003](<docs/adr/0003-embedded-ticket-review-and-gated-spec-writeback.md>)、[ADR-0004](<docs/adr/0004-retire-mat-skills-and-converge-to-personal-lineage.md>) 与 [ADR-0005](<docs/adr/0005-progressive-budget-and-deterministic-subcommands.md>)。

## 个人原创工作流（`own`）

「调用」列表示触发策略：**自动**可由模型按任务意图匹配调用；**仅手动**带 `disable-model-invocation: true`（及 `agents/openai.yaml` 的 `policy.allow_implicit_invocation: false`），不占常驻自动路由前缀，仅在你显式点名或运行斜杠命令时启动。

| 你现在的问题 | 使用的 Skill | 主要交付物 | 调用 |
| --- | --- | --- | :---: |
| 从真实仓库建立本地化文档治理骨架和 Agent 工作流 | [repository-docs-bootstrap](<skills/repository-docs-bootstrap/SKILL.md>) | 文档分类、唯一主来源映射、入口文件和初始化记录 | 仅手动 |
| 复杂交互拿不准，想先做原型体验再定规则 | [interaction-prototype-to-spec](<skills/interaction-prototype-to-spec/SKILL.md>) | 原型体验结论与已确认交互契约 | 仅手动 |
| 方案、架构或立项已成型，想做魏征式逆向挑刺与伪需求筛查 | [remonstrate](<skills/remonstrate/SKILL.md>) | 结构性死穴推演、阿姆达尔总账质询与攻防裁定 | 自动 |
| 把已确认的需求和决定落成规格，并同步术语、ADR 与规划（暂不拆票排期） | [decision-to-spec](<skills/decision-to-spec/SKILL.md>) | 经 `to-spec` 综合的规格、实质取舍 ADR 与主来源更新 | 自动 |
| 开启新一期立项建档、做事前切片锚定拆票独审、在途期次增量补票或生成／热替换启动 Goal | [phase-kickoff](<skills/phase-kickoff/SKILL.md>) | 开发规划、`000` 总览票、子票、切片锚定非作者拆票独审结论与可热替换 6–7 段启动 Goal | 自动 |
| 一处改动怎么验证才算过、证据够不够格 | [evidence-based-validation](<skills/evidence-based-validation/SKILL.md>) | 由轻到重、带长日志回读锚点与缓存保护纪律的五字段单改动验证卡 | 自动 |
| 一个阶段、版本或里程碑是否达到交付标准 | [phase-acceptance](<skills/phase-acceptance/SKILL.md>) | 绑定固定候选的验收总状态、双审与规格回写核验、待人工与结项收尾项 | 自动 |
| 文档迁移或改名后是否有断链、过期规则与状态漂移 | [docs-integrity-audit](<skills/docs-integrity-audit/SKILL.md>) | 文档完整性审计结论与获准机械修复记录 | 自动 |
| 需要给独立 Agent 编写有边界的外包调查委托 | [research-brief](<skills/research-brief/SKILL.md>) | 独立可执行的调研任务书与接收标准 | 仅手动 |
| 准备记录版本改动，确认或预授权后写入双日志、提交或推送 | [changelog-writer](<skills/changelog-writer/SKILL.md>) | 同源 `CHANGELOG.md`／`CHANGELOG.txt` 与经读回核验的 Git 动作 | 自动 |
| 一组 Skill 更新后，核对真实触发条件与转交关系 | [skill-workflow-visualizer](<skills/skill-workflow-visualizer/SKILL.md>) | 选择表、Mermaid 工作流图与配置冲突清单 | 仅手动 |
| 精简、重编排 Skill 工作流、控体积与锚点密度或清退死重项 | [skill-workflow-orchestrator](<skills/skill-workflow-orchestrator/SKILL.md>) | 主入口收敛、红线与体积预算审计、门禁升格与新 Skill 评估方案 | 仅手动 |

## Mo’s 通用改写（`-mos`）

| Skill | 用途与边界 | 调用 |
|---|---|---|
| [code-review-mos](<skills/code-review-mos/SKILL.md>) | 面向个人与 `/goal` 主会话的独立收尾双审：绑定候选内容摘要拉起全新上下文非作者五项代码契约整审子代理＋按需亲自读原图视觉审阅子代理（默认继承主力模型，保深度推演压回传水词，返修交原会话复核防抽卡） | 自动 |
| [research-mos](<skills/research-mos/SKILL.md>) | 当前会话主责第一手来源取证与逐结论引用；有协作授权的主负责人可按需调一层辅助，不强制先转派 | 自动 |

> **运行时与验证边界**：全仓 `SKILL.md` 核心禁区与停止条件均前置在前 40 行内防压缩截断，并受单篇 `<= 4,200` 字符与可执行锚点密度门禁约束（特定子模式细则按需拆入 `references/`），但**不替代宿主运行时权限沙箱**；`evals/` 为评测场景库而非默认端到端通过证明。

## 共同工程原则

- **从最直接的问题切入**：上表不是强制串行流水线。跑一条指定测试命令不写验证卡，单处改动不做阶段验收，方向空白时不启动逆向挑刺，任务书交付后不原地等派发。
- **严格区分事实、推断与决定**：Git 差异、运行证据、调研发现与用户确认不得互相冒充；本机单测、离屏／mock 与真机／生产环境能证明的边界严格分离。
- **确认关口显式保留**：产品取舍与原型体验由用户拍板；文档同步与 Git 写操作遵循有效授权（已有同范围有效批准直接复用，不机械重问）。
- **唯一主来源与按需转交**：每条现行规则只维护一个主来源。`decision-to-spec` 读取并执行真实上游 `to-spec` 综合完整规格（不在本仓维护第二套规格模板）。

> **实战入门与人机职责指南**：面向会写代码、想系统掌握多会话 Agent 编排与维护者职责的开发者，完整真实工程期次走读见 [AI 工程工作流实战指南](<AI工程工作流实战指南.md>)。

## 安装与三种使用范围

每个 Skill 目录是独立分发单元（入口为 `skills/<name>/SKILL.md`）。日常安装复制**使用版**（`SKILL.md`、正文实际引用的 `references/` 及随包许可／`UPSTREAM.md`／可选 `agents/openai.yaml`），不复制 `evals/`；详细说明见 [安装与更新](<docs/安装与更新.md>)。

| 范围 | 清单构成 | 入口 |
|---|---|---|
| `own` | 12 个个人原创版（无后缀） | [核心集说明](<docs/分层清单.md#own>) |
| `recommended` | 本仓库全部 14 项（`own` 12＋`-mos` 2）＋上游精选 25 项，共 **39** 项 | [manifests/recommended.json](<manifests/recommended.json>) |
| `all` | `own` 12 项＋保留上游精选 37 项，共 **49** 项（保留上游原 `research`／`code-review`，非推荐档严格超集） | [manifests/all-used.json](<manifests/all-used.json>) |

## 仓库机械自检、确定性门禁与配对回归评测

1. **全仓结构、体积预算与按需已装目录安全审计**（纯 Python 标准库，默认零本机外部依赖）：

```powershell
python -B scripts/check_repo.py
# 按需对本机已安装共享源执行高危可执行外发扫描与触发描述重叠审计：
python -B scripts/check_repo.py --audit-installed "$env:USERPROFILE\.agents\skills"
```

2. **隔离 Git 夹具、确定性工作流子命令与 `pass^k` 配对判退**（[scripts/workflow_eval.py](<scripts/workflow_eval.py>) 与 [scripts/run_skill_eval.py](<scripts/run_skill_eval.py>)）：

```powershell
# 票据依赖图、在途补票冻结围栏与双日志脱敏/提交读回确定性校验：
python -B scripts/workflow_eval.py check-dag <issues目录>
python -B scripts/workflow_eval.py check-append <补票前issues快照> <补票后issues目录>
python -B scripts/workflow_eval.py check-changelog . --verify-head

# 路由激活配对评测（默认 --dry-run 零扣费预览计划；传 --execute 调本机 CLI 实跑并用 grade-runs 校验 pass^k 与逐题判退）：
python -B scripts/run_skill_eval.py --runner claude --trials 3
python -B scripts/workflow_eval.py grade-runs <candidate.json> --baseline <baseline.json>
```

内置 9 个隔离 Git 夹具（`optional-followup`、`required-device`、`missing-required-review`、`custom-exit-code`、`approved-unchanged`、`approved-changed`、`decision-scope`、`spec-entry`、`reuse-evidence`）；路由辨别力评测集见 [evals/activation.json](<evals/activation.json>)，历史记录见 [2026-10-22 正文精修评测](<evals/results/2026-10-22-正文精修评测.md>)。

## 许可

全仓十四个目录均采用 **MIT** 许可：十二个个人原创版适用根 [LICENSE](<LICENSE>)；`code-review-mos` 与 `research-mos` 保留原版权与各自目录内完整 MIT 许可证，单独分发要求见 [来源与许可](<docs/来源与许可.md>)。
