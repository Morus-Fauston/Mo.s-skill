# Changelog

## v0.15.1 (2026-12-18 13:54)

### 文档

- **根级 AI 工程工作流与人机职责实战指南**：新增 [AI工程工作流实战指南.md](AI工程工作流实战指南.md)，面向有编码基础但缺少多会话 Agent 编排经验的开发者，以 `RustedWarfare-Reforge` 跨端工程迭代为实例拆解完整个人重工业工作流：
  - 界定“极度缺时间但判断精准”的维护者预设、6 道不可外包主权与 5 类常见“手痒反模式”；
  - 按实际操控体感划分显式斜杠开关、半手动阶段口令（如立项拆票须由人明确下令触发）与全自动执行护栏三层配合关系，并给出兼容 `/goal` 与普通会话的跨宿主 Git Worktree 三窗口编排拓扑；
  - 提供期次总览票、6–7 段阶段启动 Goal 与冻结验收清单配对报告三份脱敏构件骨架，穿插事前切片独审、在途差集补票、双工作树互斥并行与唯一固定候选封板排险实录，并附 1／9／15+ 票规模成本拐点、注意力带宽总账与三阶渐进上手路线。
- **领域术语表与入口导航同步**：[GLOSSARY.md](GLOSSARY.md) 新增 `维护者（Maintainer）` 词条并消除 `完成交回` 中的角色称谓混用；[README.md](README.md) 在共同工程原则下补充根级实战指南入口。

### 技术

- **文档门禁与脱敏自检**：全仓结构预算门禁及新增根级文档的相对链接可达性、公开脱敏核验通过。

---

## v0.15.0 (2026-12-16 23:35)

### 新增

- **`phase-kickoff` 在途期次增量补票快径与切片锚定提速协议**：在 [skills/phase-kickoff/](skills/phase-kickoff/SKILL.md) 增设第四分流模式“既有／在途期次增量补票”，并拆分按需参考页 [review-and-append.md](skills/phase-kickoff/references/review-and-append.md)——补票前对齐活跃兄弟 Worktree 活文件，将 `completed`／`awaiting-human`／`in-progress` 子票划为硬只读冻结区（仅顺延未被已交付源码 `FRONTIER-STUB` 硬绑定的未启动 `blocked` 尾票，活 `000` 总览强制局部替换，规格改旧标题留 `<a id>` 锚点）；写子票前执行 30 秒契约微检（实读被调 API 函数体与默认参数、查新增枚举全集单测、追空值／委托状态机闭合、`git show --stat` 核版本消费者，文件级窄白名单闭合一层调用链并为距单文件行数上限 `< 50` 行的文件预留同包新建辅助文件许可）；派发拆票独审必传 `path:Lstart-Lend` 边界切片锚定包与两段式读取预算（首轮精读锚点、疑点 `<= 6` 次定点单跳、禁无疑点全文通读 `> 200` 行大文件），保留内部深度反例推演但要求无缺陷通过项一行合并回传；在途扩围直接输出带幂等跳过已交付票语义的完整 6–7 段刷新版阶段启动 Goal 供热替换活跃 `/goal`。
- **确定性工作流门禁子命令与 `pass^k` 配对回归跑测器**：[scripts/workflow_eval.py](scripts/workflow_eval.py) 新增 `check-append <before_dir> <after_dir>`（静态校验冻结票零篡改、`000` 已勾选 `- [x]` 零回退与新 DAG 无环）、`check-changelog <repo_dir> [--verify-head]`（校验双日志零忽略私有路径反引、零主机用户绝对路径、零审阅回执、`CHANGELOG.txt` 行宽 `<= 200` 及提交后 `HEAD` 与 `CHANGELOG.txt` 顶块逐字一致）及 `grade-runs`（计算 `pass@k`、`pass^k`、Token 均值变化与 SAGE 式非对称逐题回归阻断）；新增 [scripts/run_skill_eval.py](scripts/run_skill_eval.py) 支持调本地 CLI 执行 `with/without` 路由激活配对评测（默认 `--dry-run` 零额度消耗，显式传 `--execute` 实跑）。
- **静态体积预算、锚点密度与已装供应链审计门禁**：[scripts/check_repo.py](scripts/check_repo.py) 新增单篇 `SKILL.md <= 4,200` 字符、单条 `description <= 260` 字符（全仓总计 `<= 2,600` 字符）与重型流程可执行反引号锚点下限校验，并新增可选参数 `--audit-installed <skills_dir>` 按需扫描已安装上游集的高危可执行外发模式与跨目录 `description` 词项碰撞。

### 调整

- **触发策略调整与低信噪比／抢触发清单瘦身（调用方式变更）**：移除 `skills/discernment-nudge-mos/` 并将 [research-brief](skills/research-brief/SKILL.md) 改为仅手动触发（`disable-model-invocation: true` 及 `agents/openai.yaml` `allow_implicit_invocation: false`，调用时须显式点名 `$research-brief` 或 `/research-brief`）；从 `manifests/recommended.json` 与 `manifests/all-used.json` 清退 `discernment-nudge`、`doc-coauthoring`、`diagnosing-bugs`、`git-guardrails-claude-code`、`ask-matt`、`triage`、上游已移除的 `setup-pre-commit`、`setup-matt-pocock-skills`、`brand-guidelines`、`web-artifacts-builder`、`frontend-design` 及个人随笔写作组并记入 `excluded_from_selection`，全仓收敛为 14 项纯 MIT 源码（`own` 12＋`-mos` 2；9 自动＋5 仅手动）与 `own` 12／`recommended` 39／`all` 49 三档清单。
- **重型流程正文精简、审阅回传降噪与验证缓存保护**：渐进下沉并精简 `phase-kickoff`、`changelog-writer`、`code-review-mos` 与 `remonstrate` 描述及正文体量；`code-review-mos` 保持对被改源码完整读取的同时同步“保内部深度反例推演、无缺陷通过项一行合并回传、R2 仅核增量 diff 极简回传”；[evidence-based-validation](skills/evidence-based-validation/SKILL.md) 增补超长日志回读锚点（仅记退出码、失败摘要、日志路径与一行重跑命令）及 `< 20` 轮短会话禁高频改写前序历史防击穿 Prompt Cache 原则；`skill-workflow-orchestrator` 纳入体积预算与死重清退准则。

### 文档

- **领域模型、ADR 与入口文档同步**：[GLOSSARY.md](GLOSSARY.md) 新增 `在途补票` 并更新 `阶段启动 Goal` 热替换幂等续接定义；新增 [ADR-0005](docs/adr/0005-progressive-budget-and-deterministic-subcommands.md) 记录静态体积预算、分模式参考页与纯标准库确定性子命令取舍；同步更新 [README.md](README.md) 与 `docs/{分层清单,安装与更新,来源与许可}.md`。

### 技术

- **评测分级与回归自测**：[evals/activation.json](evals/activation.json) 全量补充 `regression`／`capability` 分级、手动显式调用校验与在途补票场景，`phase-kickoff` 与 `evidence-based-validation` 扩充新评测用例；全仓 `check_repo.py`、新增子命令正反例探针与既有夹具回归全部通过。

---

## v0.14.1 (2026-12-13 16:31)

### 调整

- **退役全部 `-mat` 编排角色专版与 `For MAT` 清单（收敛为纯个人双血统仓库）**：移除 `changelog-writer-mat`、`handoff-mat`、`hunt-mat`、`implement-mat`、`review-mat`、`to-tickets-mat` 六个过渡角色目录及 `manifests/for-mat.json`（历史参考可在 `v0.14.0` 标签或 Git 历史查阅）；全仓收敛为无后缀个人原创 `own`（12 项）与 `-mos` 个人通用改写（3 项）共 15 份源码，配套清单精简为 `own`（12）／`recommended`（45）／`all`（64）三档。
- **保留多工作树静默预合并提示与通用票据校验能力**：在移除 `changelog-writer-mat` 与 `implement-mat` 前，将多工作树合流前使用对工作树与索引只读的 `git merge-tree --write-tree --name-only` 静默冲突探测提示收归 `repository-docs-bootstrap/references/ticket-governance.md`，并在 `scripts/workflow_eval.py` 中完整保留 `in-progress` 票据 `## 验收清单` 冻结防篡改解析与 `check-dag` 票据依赖图静态校验（内置隔离评测夹具精简为 9 个纯个人技能场景）。

### 文档

- **领域术语、ADR 与入口文档同步**：`GLOSSARY.md` 与 `skill-workflow-orchestrator` 由三后缀血统收敛为双血统命名（`own`／`-mos`）并清理编排底座专属词条；新增 `docs/adr/0004-retire-mat-skills-and-converge-to-personal-lineage.md` 并在 `ADR-0001`、`ADR-0002` 标注对应双轨条款已被替代；同步更新 `README.md`、`docs/{分层清单,安装与更新,来源与许可}.md`、`manifests/recommended.json`、`evals/activation.json` 及 `remonstrate`、`research-mos`、`repository-docs-bootstrap` 中的残余括注。

### 技术

- **检查器瘦身与禁回流守卫**：`scripts/check_repo.py` 移除 `for-mat.json` 母集角色锁对账并将 `-mat` 目录后缀与已退役路径列入禁回流检查；全仓 15 个 `SKILL.md` 前 40 行红线闭合、95 条 Markdown 链接与锚点校验及回归探针通过。

---

## v0.14.0 (2026-12-13 16:16)

### 新增

- **期次立项事前非作者“拆票独审”门禁**：在 `phase-kickoff` 内嵌全新上下文只读子代理拆票独审关卡（默认继承主力模型，返修回原会话定向复核、最多 2 轮收敛，无隔离子代理宿主诚实降级标注为作者自查），在票据进入 `in-progress` 冻结验收清单前对删票反问粒度、探路前置与前沿桩核销、日常测试入口可达、DAG 无环写域互斥、Git 授权零扩权与末票规格回写执行六项核查；同时开放面向轻量单线票据与拆票草案的单审入口及基于既有 `000` 总览仅补启动 Goal 模式。
- **纯标准库本地票据依赖图（DAG）静态校验**：`scripts/workflow_eval.py` 新增 `check-dag <issues目录>` 子命令，零外部数据库依赖即可静态核验票据六态合法性、`依赖于：` 零幽灵引用、DFS 严格无环及 `in-progress` 票无 `blocked` 前置，并确定性导出当前 `ready-for-agent` 可领取队列。
- **领域术语与架构决策扩展**：`GLOSSARY.md` 拓宽 `非作者独审` 覆盖事前拆票与事后交付，新增 `拆票独审`、`前沿桩` 与 `发现工作` 词条；新增 `docs/adr/0003-embedded-ticket-review-and-gated-spec-writeback.md` 记录拆票独审内嵌 `phase-kickoff`（不增拆第 22 个 Skill 防路由稀释）及受控规格双向收敛的取舍依据。

### 调整

- **拆票粒度双问、SDD 排程与按实际授权裁剪启动 Goal**：`phase-kickoff`（及 `to-tickets-mat` 轻量排程准则）写入“删票反问”独立价值判断、既有共享能力复用核查、“最小根不变量／观测诊断基建先行、紧接最高风险探路切片”排程顺序、带接替票号与移除验收项的显式前沿桩（`FRONTIER-STUB`）、三档爆炸半径标签、日常测试入口发现可达核实、性能／探索票“调查问题 vs 主指标改善承诺”双口径及末票报告简短收益／可前置检查回看；末票、`000` 总览与阶段启动 Goal 改为严格按已确认 Git 授权裁剪（仅批本地提交时严禁套写推送与创建 PR），公开规划文档严守零反链私有票据。
- **被审候选快照绑定、受控规格收敛与衍生问题分流**：`code-review-mos`、`evidence-based-validation` 与 `phase-acceptance` 统一绑定被审候选内容身份（提交 SHA 或基点 SHA＋自有非日志变更摘要，改动任一非日志文件须增量复核，期末验收须先锁定最终候选 SHA）；明确严禁执行子票顺手改写正式规格洗白未获批偏离，已批准契约微调在末票与阶段验收封期前经 `decision-to-spec` 强制回写核销；`implement-mat` 与票据管理基线约定执行期发现的非本票问题统一归入 `发现的衍生问题（Discovered Work）` 专段分流；`remonstrate` 修正代码与拆票审阅分流指引并补入“队列库存转移（Queue/WIP Shift）”挑刺视角。
- **双日志详略按影响分级与技术成果表达校准**：`changelog-writer` 与 `changelog-writer-mat` 明确按实际影响决定详略，将“一句简短概括”严格限定于常规验证摘要，工具、诊断手段、算法行为与构建／测试基础设施按实际价值写明能力与适用边界；规定 `CHANGELOG.txt` 压缩时不得丢失会改变结论的破坏性触发条件、迁移步骤与反方向性能／资源退化，并将 `git merge-tree --write-tree` 预检精确界定为对工作树与暂存区只读（区分退出码 `0` 无冲突、`1` 有冲突与其他异常）。

### 修复

- **Windows 下忽略路径漏检与跨根链接拦截**：`scripts/check_repo.py` 将 `find_git_ignored` 切换为 `git check-ignore --stdin -z` 字节流 NUL 分隔模式，消除 Windows 换行符导致的 `.gitignore` 私有链接漏判，并对 Git 执行异常与越出仓库根的相对链接直接报错；新增未入库公开链接目标提示与 `--strict-tracked` 严格入库检查开关。
- **清单身份、母集 1:1 集合划分与冻结清单解析漏洞修复**：`manifests/for-mat.json` 将方法吸收（`absorbs`）与入口替换（`replaces`）解耦，`scripts/check_repo.py` 补齐 `name == 目录 == frontmatter` 三合一、单清单去重、`to-spec` 依赖可达、`recommended` 与 `for-mat` 母集 1:1 无重叠集合划分、角色锁、4 个仅手动入口策略及使用版分发单元完整性校验；`scripts/workflow_eval.py` 修复紧邻重复 `## 验收清单` 绕过冻结的解析漏洞，并为实施夹具增加回归测试“旧代码失败、新代码通过”实跑校验与阶段验收缺必需独审阻塞夹具。

### 技术

- **评测题库扩充与全仓正反例回归核验**：`phase-kickoff`、`changelog-writer`、`changelog-writer-mat`、`implement-mat`、`phase-acceptance` 及 `evals/activation.json` 共新增 19 个粒度裁决、双日志取舍、冻结防篡改与口语近似请求分流场景；`check_repo.py`、对抗篡改探针与 `git diff --check` 全部通过。

### 文件变更表

| 文件／目录 | 变更 |
|:-----|:-----|
| `docs/adr/0003-embedded-ticket-review-and-gated-spec-writeback.md`、`GLOSSARY.md` | **新增** `ADR-0003`；扩展 `拆票独审`、`前沿桩`、`发现工作` 词条并拓宽 `非作者独审` |
| `skills/phase-kickoff/`、`skills/to-tickets-mat/SKILL.md` | 内嵌事前非作者拆票独审门禁与轻量单审／仅补 Goal 模式，合入删票反问、探路前置、前沿桩、性能双口径、按授权裁剪 Goal 与 5 项新评测 |
| `skills/changelog-writer/`、`skills/changelog-writer-mat/` | 按实际影响定详略、解绑技术成果与常规验证摘要一句简述、强制 TXT 保留负面取舍与迁移限制、精确 `merge-tree` 预检说明并新增 5 项校准评测 |
| `skills/{code-review-mos,evidence-based-validation,phase-acceptance,implement-mat,remonstrate}/`、`skills/repository-docs-bootstrap/references/ticket-governance.md` | 绑定被审候选快照摘要、受控规格双向收敛回写、`Discovered Work` 分流、队列库存转移挑刺视角及配套评测 |
| `scripts/check_repo.py`、`scripts/workflow_eval.py`、`manifests/for-mat.json` | 修复 Windows `-z` 忽略路径与紧邻重复清单漏洞，新增 `check-dag` 票据依赖图静态校验、母集 1:1 划分／角色锁／分发单元校验与回归测试旧败新过实跑断言 |
| `evals/activation.json`、`README.md`、`docs/分层清单.md`、`CHANGELOG.md`、`CHANGELOG.txt` | 扩充 7 道口语近似请求分流题，同步入口说明、对账口径与 `v0.14.0` 版本记录 |

---

## v0.13.1 (2026-12-08 02:26)

### 修复

- **更新日志公开克隆脱敏、路径泛化与提交读回闭环**：在 `changelog-writer` 与 `changelog-writer-mat` 收集改动首步强制先读 `.gitignore` 执行“公开克隆视角测试”，将命中忽略规则的私有路径、未入库脚本、私有内部编号及未公开预案标题全部转化为公开行为描述或剥离；规定主机侧运行路径统一泛化为 `%USERPROFILE%`、`$HOME`、`<temp>` 或公开相对路径，写盘前执行三零脱敏自检，并在 `git commit -F` 后强制跑 `git log -1 --format="%B"` 逐字读回与索引残留核查。
- **消除纯文本巨型单行诱导与内部审阅回执外溢**：两份 `changelog-format.md` 废除“能一行说完就一行”的拼行写法，改为每行聚焦单一简短要点、多事项拆为 `- ` 子要点分行；明确内部审阅回执口令、子代理会话标识、精确字节数与细碎用例计数只留单票报告，日志 `技术` 类仅用简短自然语言概括通过的公开测试面与构建结果。
- **前 40 行红线补齐阶段预授权一票一提交快径**：在 `changelog-writer/SKILL.md` 头部红线内直接声明——已具备明确有效的同任务确认或长程 `/goal` 阶段预授权且范围无越界时直接按规执行，防止长会话上下文压缩截断尾部后在免打扰窗口误停请批。

### 调整

- **跨 Skill 公开／私有单向引用与防反引守卫**：`code-review-mos` 与 `review-mat` 将“待入库公开文件反向引用 `.gitignore` 私有路径／未公开预案或残留本机盘符用户路径”纳入阻断检查；`phase-kickoff` 总览与启动 Goal 模板嵌入一票一提交公开脱敏与逐字读回纪律；`decision-to-spec`、`docs-integrity-audit`、`research-brief`、`research-mos` 与 `interaction-prototype-to-spec` 补齐公开入库文档防跨界私有死链、主机路径泛化及临时原型服务清理边界。

### 技术

- **评测覆盖与机械检查加固**：`changelog-writer/evals/evals.json` 新增公开克隆脱敏与阶段预授权快径两项高仿真场景；`scripts/check_repo.py` 新增批量 `git check-ignore` 公开文档跨界死链拦截、双日志审阅回执防泄与 `CHANGELOG.txt` 单行长度上限断言，全仓自检与 `git diff --check` 通过。

---

## v0.13.0 (2026-12-08 02:12)

### 新增

- **原创期次立项建档技能 `phase-kickoff`**：打通“正式规格同步 → 开发规划文档 → `000` 期次总览票与纯目录导航 → 单职责子票与待派发红线 → 6–7 段工具无关精简启动 Goal”五步闭环，内置开发规划、`000` 总览、单票与启动 Goal 四件套通用模板，落实 `>= 3` 票独立建期次门槛与 `1–2` 票跨线伴生任务复合编号归并（`own` 增至 12 项）。
- **个人北桥收尾双审技能 `code-review-mos`**：基于 Matt Pocock `code-review` 深度改写并替换 `recommended` 中的上游原版；废除限 400 字的双碎片拆审，升级为“1 个全新上下文非作者五项代码契约整审子代理（含基线规范锁定、反做题式硬编码特判与测试零减覆盖）＋ 按需 1 个全新上下文亲自读原图视觉审阅子代理（覆盖沙箱与同级兄弟 Worktree 跨目录读图边界）”，默认显式继承主力模型（`Model: "inherit"`），强制 `Blocking`／`Advisory` 分级、原审阅会话定向返修复核（防抽卡重审）与无子代理宿主的诚实自查降级声明。
- **期次与双审领域建模**：`GLOSSARY.md` 新增 `期次`、`跨线伴生票`、`期次总览票`、`输出报告`、`阶段启动 Goal`、`阶段授权`、`暂行方案`、`收尾双审`、`固定候选` 与 `调参熔断` 词条；新增 `docs/adr/0002-phase-kickoff-and-dual-review-split.md` 记录个人北桥与 `Matre` 南桥职责双轨分治取舍。

### 调整

- **文档初始化升级为双档自适应治理基线**：`repository-docs-bootstrap` 按仓库真实规模区分「轻量单线档」与「多期演进工程档」，吸收 `000` 期次总览四层防流水、单票与同目录 `<唯一编号>-输出报告.md` 分离（无交付禁预建空报告）、阶段授权随合入自动失效 vs 暂行方案到期复评、开发期零死兼容可选声明及导航入口 `维护/更新` 元信息；`docs-integrity-audit` 同步新增导航页带日期进度播报、过期临时授权滞留与空占位报告审计项。
- **收尾固定候选与长程止损熔断纪律**：`phase-acceptance` 强制期末组合回归、打包冒烟与双审绑定同一固定候选版本／SHA 并补充合入后 6 步结项归档回收清单；`review-mat` 明确非视觉改动免视觉审阅防过度流程化并要求列出亲自读图路径清单；`implement-mat`、`hunt-mat` 与 `evidence-based-validation` 统一接入“改前亲读完整函数签名与默认参数、L1→L2→L3 漏斗与守护热驻、连续 2 轮无进展停手查调用链、同一根因连续 3 轮调参熔断（硬红线报阻塞／边缘极限保全转已知限制）”。

### 修复

- **分组验收清单冻结接缝修复**：将 `scripts/workflow_eval.py` 中 `## 验收清单` 结束边界收紧为同级／上级标题 `^#{1,2}\s+`，将清单内 `###` 分组子标题一并纳入冻结序列并拒绝混入非勾选文本，同时将单票模板中的 `未覆盖边界` 移出 `## 验收清单`，消除带子标题票据被静默漏检的风险。
- **更新日志强制脱敏、特殊段去空占位与并行版本号规范**：在 `changelog-writer` 与 `changelog-writer-mat` 前置强制脱敏红线（核对 `.gitignore` 严防泄露会话状态、本机／用户信息及私有未公开文档或论文预案），废除特殊段落无内容强制写“无”占位的旧规（改为按需启用、无则省略），并补齐多线并行修饰短后缀版本号 `vX.Y.Z-<short-slug>` 及合入主干时支线双日志整块保留规范。

### 文档与技术

- **清单对账与检查器加固**：全仓更新为 21 份源码（`own` 12／`-mos` 3／`-mat` 6），四档同步为 `own` 12／`recommended` 45／`all` 64／`For MAT` 33（母集 `28 + 5 + 3 + 9 = 45` 完整闭合）；`scripts/check_repo.py` 新增本机路径防泄扫描、改写包 `UPSTREAM.md`／许可证校验、`for-mat.json` 母集对账与治理入口防日期流水播报检查，21 个 `SKILL.md` 前 40 行红线与 138 条本地链接／锚点校验全绿。

### 文件变更表

| 文件／目录 | 变更 |
|:-----|:-----|
| `skills/phase-kickoff/` | **新增** — 原创期次立项五步建档技能、四件套标准模板、`openai.yaml` 与评测集 |
| `skills/code-review-mos/` | **新增** — 个人北桥独立收尾双审技能（代码整审＋按需视觉读图门禁）、MIT 溯源与评测集 |
| `GLOSSARY.md`、`docs/adr/0002-phase-kickoff-and-dual-review-split.md` | 扩展 10 项期次治理与双审术语，新增南北桥立项与双审分治 ADR |
| `skills/repository-docs-bootstrap/`、`skills/docs-integrity-audit/` | 升级轻量／多期双档治理骨架，补入总览防流水、报告分离、临时权限生命周期与入口播报审计 |
| `skills/{phase-acceptance,review-mat,implement-mat,hunt-mat,evidence-based-validation}/` | 补齐固定候选冻结、双审读图路径留痕、亲读函数签名、2 轮止损与 3 轮同根因调参熔断 |
| `skills/{changelog-writer,changelog-writer-mat}/` | 前置公开日志强制脱敏与禁混会话状态红线，废除特殊段“无”字占位，新增 `vX.Y.Z-<short-slug>` 与整块合流规则 |
| `manifests/*.json`、`evals/activation.json`、`scripts/{check_repo,workflow_eval}.py` | `recommended` 切换 `code-review-mos` 并纳入 `phase-kickoff`（`12 / 45 / 64 / 33`），支持 `###` 分组清单冻结并新增防泄与对账断言 |
| `README.md`、`docs/*.md`、`CHANGELOG.md`、`CHANGELOG.txt` | 同步 21 份源码导航、四档配比、许可归属与版本记录 |

---

## v0.12.0 (2026-12-08 01:30)

### 调整

- **三后缀血统命名统一与专版目录迁移（破坏性路径变更）**：确立「无后缀个人原创／`-mos` 个人通用改写／`-mat` 编排职责专版」三后缀命名铁律，面向由初代封仓工程 `MAT` 演进的模块化编排底座 `Matre` 对齐契约表述并移除硬编码路径。
  - 迁移路径：`skills/handoff-for-mat/` → `skills/handoff-mat/`，`skills/mat-changelog-writer/` → `skills/changelog-writer-mat/`，`skills/hunt/` → `skills/hunt-mat/`（彻底消除与个人全局 Waza `hunt` 的同名覆盖隐患）
  - 同步更新 `manifests/for-mat.json`、各包 `UPSTREAM.md`／`evals.json` 及现行文档引用；历史已发布版本条目与历史评测记录保留原名不改写
- **长程交接基线与写前冒烟自检**：`handoff-mat` 交接正文新增代码工作区基线健康度（`Clean`／`Broken` 附已知失败定位）与最小冒烟验证命令，明确同会话自动压缩后优先重读磁盘记录头部状态；`implement-mat` 规定进入代码工作区写任何新代码前必跑最小基线冒烟自检，发现未登记静默破损立即挂起上报、严禁盲修非本票代码。
- **独审双源基线锁定与反妥协放行**：`review-mat` 将编码规范／既有公共测试锁定至派工基线或目标合并分支，将验收条件／Checklist 锁定至系统记录或 `in-progress` 冻结基线，显式绑定 Worktree 与送审快照身份；补入反特判做题式过测、按需视觉门禁亲自读图硬纪律及反软化放行正反例校准。
- **验证漏斗与口语触发锚点优化**：`hunt-mat` 与 `evidence-based-validation` 引入由轻到重秒级最小复现漏斗，压缩 `-mat` 系列重复防御性套话；为六个个人技能补充自然口语触发词。

### 新增

- **原创诤臣技能 `remonstrate`**：新增魏征式逆向挑刺与阿姆达尔伪需求筛查技能，与 `grilling` 形成顺向拓荒与逆向抗压互补；内置防过度设计勒索（火力对齐项目真实规模量级）与工程架构、产品立项、研究论文三类靶标矩阵，纳入 `own`、`recommended` 及 `For MAT` 主管位。
- **票据验收清单冻结断言与隔离夹具**：规定票据进入 `in-progress` 后 `## 验收清单` 条目原文与顺序冻结（仅允许翻转 `[ ]`／`[x]`）；`scripts/workflow_eval.py` 新增剥离勾选框后的原文严格相等断言与 `ticket-checklist-freeze` 评测场景。
- **常驻全仓机械自检器**：新增纯标准库脚本 `scripts/check_repo.py`（报错内嵌 `FIX:` 指引），一键核验三后缀命名、frontmatter 与 `evals.json` 对齐、全部 `SKILL.md` 前 40 行红线闭合、清单计数路径及现行 Markdown 链接与锚点完整性，解决 `v0.10.1` 遗留的无常驻校验入口问题。
- **领域术语表与架构决策记录**：新增根级 `GLOSSARY.md` 与 `docs/adr/0001-three-suffix-lineage-and-matre-boundary.md`。

### 架构改进

- **全仓 `SKILL.md` 头部防截断治理**：顺应长会话压缩后单 Skill 头部保留、尾部截断规律，在 `skill-workflow-orchestrator` 立规（并纳入硬约束升格机械门禁与低采纳率审阅降噪维度），将全仓 19 个 `SKILL.md` 的核心权限禁区与停止条件全部前置收拢至前 10～28 行。
- **Worktree 写域隔离与静默预合并冲突探测**：`to-tickets-mat` 为并行开发票声明互斥写域与确定性分支槽位 `mat/<ticket-id>-<short-slug>`；`implement-mat` 与 `bootstrap-checklist.md` 升级为同级兄弟目录 Worktree 优先、受限环境降级同树协调，补齐 `.worktreeinclude`、端口／重型测试互斥、测试与 Lint 目录排除及禁用跨树 `git stash`；`changelog-writer-mat` 在串行合入准备前增加只读 `git merge-tree --write-tree --name-only` 静默冲突扫描，发现冲突退回原 Worktree 处理。
- **文档初始化基线同步实战经验**：`repository-docs-bootstrap` 参考文档同步 `research-mos`／`remonstrate` 路由、兼容 `CONTEXT.md` 与 `GLOSSARY.md` 二选一、统一输出 `.md` 覆盖外部通用 Skill 默认生成 `.html` 报告，以及普通票按范围连续推进与期次结项归档防堆积规则。

### 文档

- **现行态说明瘦身同步**：清洗 `README.md`、`docs/分层清单.md`、`docs/安装与更新.md` 与 `docs/来源与许可.md` 中的版本补丁账本腔，同步 19 份源码与四档清单计数（`own` 11／`recommended` 44／`all` 63／`For MAT` 33）。

### 技术

- **机械自检与夹具回归**：`python -B scripts/check_repo.py` 通过（19 个 Skill 前 40 行红线 100% 闭合，125 条本地链接与锚点零失效），`scripts/workflow_eval.py` 既有夹具及 `ticket-checklist-freeze` 三类篡改反例拦截自测全绿，`git diff --check` 通过。

### 文件变更表

| 文件／目录 | 变更 |
|:-----|:-----|
| `GLOSSARY.md`、`docs/adr/0001-three-suffix-lineage-and-matre-boundary.md` | **新增** — 领域术语主来源与三后缀／`Matre` 契约解耦 ADR |
| `scripts/check_repo.py` | **新增** — 常驻全仓命名、前 40 行红线、清单与链接锚点自检脚本 |
| `scripts/workflow_eval.py` | 新增 `in-progress` 验收清单原文冻结严格相等断言与 `ticket-checklist-freeze` 夹具 |
| `skills/remonstrate/` | **新增** — 原创魏征式逆向挑刺技能正文、`openai.yaml` 与评测场景 |
| `skills/handoff-mat/`、`skills/changelog-writer-mat/`、`skills/hunt-mat/` | 由原异形目录重命名迁移，补齐基线冒烟、`git merge-tree` 预检与秒级复现漏斗 |
| `skills/implement-mat/`、`skills/review-mat/`、`skills/to-tickets-mat/` | 补齐写前冒烟自检、Worktree 隔离、双源基线规范锁定、反软化放行与确定性分支槽位 |
| `skills/*/`（其余 12 个个人与 `-mos` 目录） | 前 40 行核心红线前置、重编排规则扩充、口语触发词与多期工程治理基线同步 |
| `manifests/*.json`、`evals/activation.json` | 同步 `remonstrate` 与三后缀路径，四档更新为 `11 / 44 / 63 / 33` |
| `README.md`、`docs/*.md`、`CHANGELOG.md`、`CHANGELOG.txt` | 现行态说明重写与版本记录同步 |

### 已知问题

- 部分保留上游方法仍含原生子代理或交互提问接缝，待 `Matre` 各模块建仓后做运行时接入核验。

### 刻意不做

- 不在本仓捆绑特定宿主的运行时 `hooks/` 脚本底座，维持 Skill 正文协议中立。

---

## v0.11.1 (2026-11-13 22:53)

### 修复

- **同步上游下架**：Matt Pocock Skills 已移除 `resolving-merge-conflicts`，从 `recommended` 和 `all` 删除该项，并移除 `For MAT` 中对应的排除条目。同步 README、分层清单和安装说明，三档分别为 43、62、32 项。

### 调整

- **主动查找审阅规范**：`review-mat` 从送审路径出发查找适用的编码、接口和测试规范，同时检查根目录的 `CODING_STANDARDS.md`、`CONTRIBUTING.md` 及其引用。

### 文档

- **更新上游观察记录**：`implement-spec` 已进入上游工程类，按票据依赖并行实施并汇入同一集成分支。待验证多 worktree、并行派工与结票流程后再考虑纳入。
- **记录个人试用计划**：下次编写个人项目 PR 正文时试用 `pr`，根据前后证据、回滚难度和影响范围对审阅的帮助决定是否推荐。保留 `retro` 作为按需试用项。

### 技术

- **静态校验**：三个清单通过 UTF-8 JSON 解析，逐项计数为 43、62、32，`git diff --check` 通过。

### 已知问题

- 无。

### 待完成

- 在下一次个人项目 PR 中试用 `pr`，并通过实际 MAT 审阅验证 `review-mat` 的规范查找行为。

### 刻意不做

- 本次只更新仓库清单和审阅规则。新增上游 Skill 留待试用，旧 Skill 的本机卸载另行决定。

---

## v0.11.0 (2026-11-02 00:57)

### 调整

- **推荐研究入口迁移**：recommended 使用本仓库 research-mos 替换原 research，总数保持 44 项，由 11 个本仓库来源和 33 个上游来源组成。
  - 读取推荐清单时需同时处理 localSkills 与 packages，不能再只枚举上游包
  - 研究默认由当前会话负责，不强制先派子代理；有资格的主负责人可按需使用辅助，仍负责关键证据核验与最终结论
- **提交员规则对齐**：mat-changelog-writer 改为全项目唯一提交员跨仓顺序办理正式批次，补清角色／会话、合法空规范、冻结协调与未知结果处理；日志和具体差异仍只交主管审阅。
- **个人与 MAT 方法分开**：MAT 专版不替换个人代码审阅、实施、拆票、交接或 Waza hunt；四个原有手动入口保持调用策略。

### 新增

- **Mo’s 通用改写**：新增 research-mos 和 discernment-nudge-mos，分别用于可追溯调查与按对话语言表达的判断提醒。
  - 标题及显示名采用 Research、Discernment Nudge；提醒不固定英文结尾，保留按需触发、排除条件和同一对话最多一次的限制
- **MAT 工作方法**：新增 to-tickets-mat、implement-mat、review-mat、handoff-for-mat 和 MAT 专用 hunt。
  - 拆票覆盖开发、调查、文档和验证；实施完成交回而非自行提交
  - 审阅统一处理代码、报告及混合成果，当前会话直接审，作者自查不等于正式独审
  - 交接通过专用工具保存到受管项目 .TEAM/handoff/，不自动发送、创建接手会话或改变执行状态
- **For MAT 完整配套**：新增明确来源清单和五类型分配，包含 27 项基础方法与 5 项手动专题，共 32 项；本仓库提供 17 项，上游提供 15 项，不自动跟随推荐档更新。
- **评测与来源资料**：七个新目录附带 48 项场景，加上现有提交员 11 项，八项方法合计 59 项场景；补齐来源、修改说明、MIT／Apache-2.0 许可及两份通用方法的调用元数据。

### 文档

- **配套导航同步**：README、分层清单、安装与来源说明覆盖当前 18 份正文，区分源码数量、档位选择、实际安装和运行验证。
- **安装资源补齐**：明确初始化方法的四份参考文件、工作流可视化与编排的参考文件，以及派生包的来源／许可文件，避免只复制正文导致缺件。
- **范围差异说明**：own 保留原 10 项，all 保留原 63 项；all 暂不是新版 recommended 的严格超集。提醒本地化版的日常推荐替换尚未决定，For MAT 中仅提供给主管。

### 技术

- **有界静态核查**：八项正文与 59 项场景完成结构和本地引用检查；配套清单的 30 项一致性断言通过，78 个本地链接与锚点可定位。
- **契约复核**：完成独立契约审阅和纸面场景推演，补清研究协作资格及审阅缺证据的处理边界；上述结果不代表场景已全量运行或 MAT 接入通过。

### 文件变更表

| 文件／目录 | 变更 |
|:-----|:-----|
| README.md、docs/分层清单.md | 新方法导航、四种范围和五类型矩阵 |
| docs/安装与更新.md、docs/来源与许可.md | 必需资源、调用策略、来源和许可边界 |
| manifests/recommended.json | 研究入口替换，明确本仓库来源与上游来源 |
| manifests/for-mat.json | 新增完整 MAT 配套清单 |
| skills/research-mos/、skills/discernment-nudge-mos/ | 新增通用改写正文、元数据、许可、来源及场景 |
| skills/to-tickets-mat/、skills/implement-mat/、skills/review-mat/ | 新增 MAT 拆票、实施与统一审阅方法及配套 |
| skills/handoff-for-mat/、skills/hunt/ | 新增 MAT 交接与排错方法及配套 |
| skills/mat-changelog-writer/SKILL.md、skills/mat-changelog-writer/evals/evals.json | 对齐角色、跨仓串行及办理边界 |
| evals/activation.json | 直接调查请求改为选择 research-mos |
| CHANGELOG.md、CHANGELOG.txt | 同源记录本版本 |

### 已知问题

- 部分保留方法仍含旧研究入口、原生委派或显式依赖接缝，尚未全部完成 MAT 定向适配；完整清单不等于调用链已验证。

### 待完成

- 新场景的实际模型行为测试，以及目标 Harness 的发现、加载与替代入口验证。
- MAT 真实身份、业务工具、交接保存、读取权限和端到端执行验证。

### 刻意不做

- 不安装或覆盖个人 Skill，不修改上游缓存、历史版本条目及历史评测。
- 不扩充 own／all，不自动替换日常提醒方法，不替用户建立 UI 制作流程。
- 不实现 MAT 产品工具、权限平台或统一安装器。

---

## v0.10.2 (2026-11-01 15:54)

### 调整

- **专版 Skill 更名为 MAT**：`sat-changelog-writer` 更名为 `mat-changelog-writer`，目录、`SKILL.md` 的 `name` 字段与全部现行引用同步更新；用途、审阅契约和分发边界未变。
  - 目录由 `skills/sat-changelog-writer/` 迁移到 `skills/mat-changelog-writer/`，Git 以重命名记录，历史可追溯
  - 正文中的「SAT 提交员」「SAT 业务入口」「SAT 隔离环境」「SAT 真实身份」等术语统一改为 MAT
  - 场景库 `evals.json` 的 `skill_name` 与场景文本同步；入口选择场景 `activation.json` 中的 `sat-not-a-batch` 改为 `mat-not-a-batch`
- **已发布条目保持原文**：`CHANGELOG.md`、`CHANGELOG.txt` 的 v0.9.0、v0.10.0、v0.10.1 条目和 `evals/results/` 的历史评测记录仍写 SAT 与 `sat-changelog-writer`，按「不改写已发布条目」原则保留；本次条目即 SAT→MAT 迁移的追溯依据。

### 文档

- **现行文档术语同步**：README 的专版描述、调用表与安装边界，以及三份 docs 的专版归属说明统一改为 MAT。

### 技术

- **Windows 文件权限修复（环境侧，非仓库产物）**：本次操作中 `skills/` 与 `.git/` 无法创建条目，判断为 Windows 文件权限缺项；按 ACL 诊断流程修复并复测通过，权限备份与回滚脚本留在 `D:\Device\dsh-acl-recovery`，不进入版本控制。

### 文件变更表

| 文件 | 变更 |
|:-----|:-----|
| `README.md` | 专版描述、调用表、安装边界共 8 处改为 MAT |
| `docs/分层清单.md` | `own` 档说明与专版归属改为 MAT |
| `docs/安装与更新.md` | 专版分发边界改为 MAT |
| `docs/来源与许可.md` | 专版许可说明改为 MAT |
| `evals/activation.json` | 场景 id `sat-not-a-batch` → `mat-not-a-batch` |
| `skills/mat-changelog-writer/SKILL.md` | 由 `skills/sat-changelog-writer/` 重命名；`name`、标题与正文改为 MAT |
| `skills/mat-changelog-writer/references/changelog-format.md` | 默认格式标题改为 MAT |
| `skills/mat-changelog-writer/evals/evals.json` | `skill_name` 与场景文本改为 MAT |

### 已知问题
- 无

### 待完成
- 无

### 刻意不做
- 不改写已发布版本条目与历史评测记录，保留原始表述
- 不修改第三方上游缓存 `.skills/upstream/` 中出现的 SAT 字样

---

## v0.10.1 (2026-10-25 23:55)

### 修复

- **上游表与来源索引的恢复**：`manifests/` 与 `docs/` 在 v0.9.0 的仓库收拢中被整体删除，上游来源索引和三档说明因此不在版本控制里；本次按收拢前的最后版本恢复与上游表直接相关的 5 个文件。
  - `manifests/all-used.json`（53 个上游 Skill 来源索引与 4 条排除项）与 `manifests/recommended.json`（34 个推荐上游选择）与删除前逐字节一致，本次未做任何改动
  - `docs/分层清单.md`、`docs/安装与更新.md`、`docs/来源与许可.md` 恢复后再修正口径，见下三条
  - v0.9.0 实际删除 16 个文件，本次恢复 5 个，其余 11 个仍处于删除状态
- **上游表复核结论**：对照本地 `.skills/upstream/` 五个上游缓存逐条核对，表内 53 条没有失效项。
  - Matt Pocock 28/28、Anthropic 15/15、Waza 8/8、Huashu Design 1/1、Kill AI Slop 1/1 全部存在，未发现改名或下线
  - 五个缓存最后一次 fetch 为 2026-10-01，`HEAD` 与 `origin/main` 一致、0 commits 落后，因此下面「未选入」的 11 条在建表时已存在，属策展取舍而非上游新增
- **三档数量口径与 SAT 专版归属**：恢复的文档按 v0.6.0 快照写作，早于 v0.9.0 新增的 `sat-changelog-writer`，会让读者以为自有 Skill 只有十个通用入口。
  - 明确 `sat-changelog-writer` 是角色限定的 SAT 专版、不复制进个人全局目录，因此不计入三档
  - 数量保持 `own=10`、`recommended=44`、`all=63`，与 `manifests` 的「53 upstream + 10 owned」自洽
  - 「十个自有 Skill」一类表述改为「十个个人版 Skill」
- **过时引用与断链**：`docs/安装与更新.md` 仍在描述 v0.9.0 已删除的 `skills/_shared/references/` 共享契约目录和被删除的校验脚本，并链接到未恢复的 `技能选择.md`。
  - 改为「每个 `SKILL.md` 自带可独立运行的最小摘要，仓库不维护共享契约目录」，并删去校验脚本提法
  - 断链改指 `README.md` 的 Skill 选择表；三份恢复文档的相对链接现为 0 断链
- **漏记的上游来源**：`docs/来源与许可.md` 的上游项目表缺 `Huashu Design`，而 `manifests` 与分层清单都记录了它；补回该来源的覆盖方向、MIT 许可与安装边界。

### 新增

- **未选入上游 Skill 的事实记录**：`docs/分层清单.md` 的排除表只列 4 项，但本地缓存中另有 11 个上游 Skill 既未选入、也不在排除项内，读者无法从表里区分「未选入」与「失效」。
  - Matt Pocock Skills 7 个：`claude-handoff`、`setup-ts-deep-modules`、`to-questionnaire`、`wait-what`、`writing-for-agents`、`migrate-to-shoehorn`、`scaffold-exercises`
  - Anthropic Skills 4 个：`academy-guide`、`claude-api`、`internal-comms`、`slack-gif-creator`
  - 写明它们不是失效条目，选入其中任何一项都需要单独决定并同步 `manifests/` 与清单

### 文件变更

| 文件 | 变更 |
|:-----|:------|
| `manifests/all-used.json` | **恢复** — 与删除前逐字节一致，53 条上游索引与 4 条排除项 |
| `manifests/recommended.json` | **恢复** — 与删除前逐字节一致，34 条推荐上游选择 |
| `docs/分层清单.md` | **恢复并修正** — 补 SAT 专版归属与 11 条未选入记录，口径改为「个人版」 |
| `docs/安装与更新.md` | **恢复并修正** — 删除 `_shared` 与校验脚本的过时描述，修断链 |
| `docs/来源与许可.md` | **恢复并修正** — 补 Huashu Design 来源行，标注 SAT 专版分发边界 |

### 已知问题

- v0.9.0 的既有条目仍写着 `docs/`、`scripts/`、`manifests/`、`.github/`「不再随仓库分发」，与本版本恢复后的状态冲突；已发布条目按规则不改写，以本条目为准。
- `docs/` 目前只有 3 篇文档，恢复后仍缺 `技能选择.md`、`工作流协作.md`、`工作流设计哲学.md` 与 ADR，导航不完整。
- 仓库没有校验入口：`scripts/validate.ps1` 仍处于删除状态，本轮 JSON 与清单一致性靠临时检查完成，不能复跑。

### 待完成

- 11 个未选入的上游 Skill 的取舍决定；触发条件是作者要调整 `all` 档范围。
- 其余 11 个被删文件（`CONTEXT.md`、`CONTRIBUTING.md`、`.github/copilot-instructions.md`、`scripts/validate.ps1`、`skills/_shared/references/` 3 份、4 篇 docs 与 ADR）是否恢复；触发条件是决定为 `docs/` 重建导航。
- 仓库仍无自动回归 runner，`evals/` 场景库没有可执行入口。

### 刻意不做

- **不改写 v0.9.0 已发布条目**：已发布版本不得修改，用新条目记录恢复事实并保留历史。
- **不代替作者做选入决定**：11 条未选入的上游 Skill 只记事实与差异，不因复核就补进索引。
- **不为 SAT 专版虚构安装口径**：`sat-changelog-writer` 依赖 SAT 的真实身份、目录裁剪与业务授权，本次只标注「不计入三档」。
- **不整体改版文档**：只在恢复内容上修口径、断链与漏记项，不重写结构与章节。

---

## v0.10.0 (2026-10-22 22:43)

### 调整

- **触发与完成条件**：精修十个个人版 Skill 的正文，按明确任务意图选择入口，减少泛词误触发、重复确认、重复验证和不必要报告。
- **规格入口**：decision-to-spec 实际读取并执行上游 to-spec，负责上下文准备、本地文档适配和一致性复核；已有完整规格的小改动保留轻量同步路径，实质取舍进入 ADR。
- **证据与验收**：复用适用于当前改动的证据，区分必需检查与可选后续；文档审计遵循实际工具退出码和项目权威来源。
- **按需编排**：原型类型依据待验证问题选择，任务书交付不等待派发；无流程图时可直接分析正文，长模板改为按需参考。
- **批准复用**：更新日志流程复用仍有效的批准，只对实质变化重新确认；SAT 专版精简长句并保留主管审阅、身份与提交边界。
- **调用策略**：保留四个仅手动入口，明确配置声明与实际运行效果需要分别验证。

### 新增

- **隔离评测工具**：增加 workflow_eval.py，支持八类夹具的准备与文件、索引、提交范围检查；不自动调用模型，产物检查不等于行为通过。
- **评测资料**：场景库扩展至 66 个行为场景、261 条期望及 21 个入口选择案例，新增正文精修评测记录。
  - 已执行七项隔离任务、四项只读任务、20 条入口选择模拟及一个无 Skill 对照；to-spec 入口修正后另完成完整规格与轻量同步两项验证。
  - 无 Skill 对照也得到正确结果，不据此宣称 Skill 必然提升效果。

### 文件变更表

| 文件 | 变更 |
|:-----|:-----|
| README.md | 更新入口、调用边界、安装依赖与评测说明 |
| skills/*/SKILL.md | 精修十个个人版正文，小幅调整 SAT 专版 |
| skills/decision-to-spec/agents/openai.yaml | 更新规格入口简述 |
| skills/*/evals/evals.json | 补充行为边界与回归场景 |
| skills/repository-docs-bootstrap/references/*.md | 同步治理、ADR 与调用规则 |
| skills/skill-workflow-orchestrator/references/proposal-template.md | 新增按需方案模板 |
| skills/skill-workflow-visualizer/references/workflow-template.md | 新增按需工作流模板 |
| scripts/workflow_eval.py、scripts/.gitignore | 新增隔离评测工具与缓存忽略规则 |
| evals/activation.json | 新增入口选择案例 |
| evals/results/2026-10-22-正文精修评测.md | 记录执行结果、版本快照和未覆盖项 |
| CHANGELOG.md、CHANGELOG.txt | 记录 v0.10.0 |

### 已知问题

- 内置 quick_validate 的字段白名单不接受四个手动入口原有的 disable-model-invocation；保留调用策略，另行检查其余结构，不将临时副本验证视为运行兼容证明。
- 场景库尚未全量执行，当前结果不证明跨模型或长期收益。

### 待完成

- 补测上游缺失、新测试边界及实际运行环境中的发现与加载行为。
- SAT 定向加载、业务入口与隔离验证仍待后续授权。

### 刻意不做

- 不新增 Skill，不因正文相似删除各自必要的边界，不将工作流编排成强制流水线。
- 本机已另行安装十个个人版并核对 37 个文件；安装不属于 Git 产物，SAT 专版及其他 Agent 副本未同步。

---

## v0.9.0 (2026-10-20 23:36)

### 新增

- **SAT 提交员专版**：新增 sat-changelog-writer，独立于个人版维护。
  - 主管确定版本、批次与写入范围；Changelog 和具体提交差异仅交主管审阅，不增加独立审阅员。
  - 明确批准后内容变化、混杂暂存、同仓库串行、本地核对后解冻及原 commit 推送跟踪。
  - 项目规范优先；无对应规范时沿用双日志及 TXT 完整区块提交信息。
- **评测场景**：新增 11 个场景、46 条期望，覆盖授权、审阅、索引污染和推送结果不明等边界。

### 文档

- **入口说明**：README 更新为十个个人版和一个 SAT 专版，区分角色限定、确认门与分发边界。

### 文件变更表

| 文件 | 变更 |
|:-----|:-----|
| skills/sat-changelog-writer/SKILL.md | 新增提交员行为契约 |
| skills/sat-changelog-writer/references/changelog-format.md | 新增独立默认格式 |
| skills/sat-changelog-writer/evals/evals.json | 新增评测场景库 |
| README.md | 更新数量、入口和适用边界 |

### 已知问题

- 场景库尚无可执行 runner，未取得模型行为评测结果。

### 待完成

- SAT 定向加载、业务入口和隔离环境验证尚未实施，需后续授权。

### 刻意不做

- 不修改个人版，不安装 Skill，不实现 SAT 工具或预设。
- 本轮只完成正文、契约和场景；静态检查不作为端到端通过证据。

---

## v0.8.0 (2026-10-20 22:53)

### 破坏性变更

- **四个 Skill 改为仅用户可调用**：`repository-docs-bootstrap`、`skill-workflow-orchestrator`、`interaction-prototype-to-spec`、`skill-workflow-visualizer` 现在只在你点名或运行斜杠命令时启动，模型不再按意图自动触发。
  - 迁移：需要这些能力时显式点名 Skill 或运行对应斜杠命令；原来依赖自动转交的用法，改由你手动发起。
  - 原因：它们会一次创建几十个文件、产生「删哪个 Skill」这类元决策、需要你先体验原型，或者本身就是给人看的分析工具。

### 新增

- **调用分档**：每个 Skill 增加 `agents/openai.yaml`，写入 `interface.display_name` 与 `interface.short_description`；四个仅手动 Skill 同时写入 `policy.allow_implicit_invocation: false`，并在 frontmatter 加 `disable-model-invocation: true`，让 Claude Code 与 Codex 表现一致。
- **画图判据**：`skill-workflow-visualizer` 增加「画图时机与分层」，明确什么情况值得画图、不值得画图，总览层与单 Skill 层如何分开，以及单张图节点上限 7 个。
- **状态复杂度判据**：`interaction-prototype-to-spec` 增加「什么算复杂状态」四条判据（状态数 ≥4、有权限分支、有异步过程、有并发冲突）；四条都不成立时只用 `ui`，不引入 `prototype`。

### 调整

- **报告默认不落盘**：六个 Skill 的报告改为默认在对话中交付结论，只有用户明确要求，或项目已有记录目录时才写文件；路径固定为 `.scratch/reports/<skill>/<YYYY-MM-DD>-<主题>.md`。六处模板正文合计从 211 行压缩到 103 行。
- **转交句改写**：12 处指向仅手动 Skill 的转交改为「提醒用户自行运行」，避免在正文里画出不存在的自动链路。
- **描述改写**：四个仅手动 Skill 的 `description` 改为面向人的一句话说明，去掉触发词列表；保持自动触发的六个 Skill 保留原触发描述。

### 技术

- `README.md` 增加「调用」列和「调用方式」一节，说明哪些 Skill 需要手动启动及原因。

### 文件变更

| 文件 | 变更 |
|:-----|:------|
| `README.md` | **调整** — 增加调用分档与报告默认行为说明 |
| `skills/*/SKILL.md` | **调整** — 调用分档、报告精简、判据补充与转交句改写 |
| `skills/*/agents/openai.yaml` | **新增** — 十个 Skill 的 Codex 界面元数据；四个含 `policy` 块 |
| `CHANGELOG.md`、`CHANGELOG.txt` | **调整** — 记录 v0.8.0 |

### 已知问题

- 无。

### 待完成

- **报告骨架仍偏长**：六处模板合计 103 行（每处 15 至 19 行），其中约一半是表格结构。若要进一步压到每处 8 至 10 行，需要把表格改成字段列表，尚未决定。
- `evals/` 仍无可执行 runner：它是评测场景库，执行方式为人工或 Agent 复核。

### 刻意不做

- **不为四个仅手动 Skill 提供自动降级**：如果某个 Agent 不支持 `disable-model-invocation`，它仍可能被自动触发；这是 harness 能力差异，不通过改 Skill 正文来兜底。
- **不引入第三方文档审计脚本**：依赖未在本机验证的运行时，且上游逐 Skill 许可未核实。
- **不新增 Skill**：本轮只做调用分档、正文减负与判据补齐。

---

## v0.7.0 (2026-10-20 22:29)

### 调整

- **仓库结构收敛**：删除 `docs/`、`scripts/`、`manifests/`、`.github/`、`CONTRIBUTING.md`、`CONTEXT.md`，仓库只保留 `README.md`、`LICENSE`、双格式更新日志和 `skills/`。README 重写为单页入口，保留十个 Skill 的选择表、共同原则和安装方式。
- **共享维护契约移除**：删除 `skills/_shared/references/` 下的工作上下文、证据状态和确认门三份参考；九个 `SKILL.md` 的维护参考行改为自包含声明，`repository-docs-bootstrap` 补齐 `## 完成条件与上下文摘要` 结构。

### 修复

- **悬空转交**：`phase-acceptance` 与 `evidence-based-validation` 中对不存在的 `qa` Skill 的转交，改为项目既有的 issue、待办或缺陷登记流程。
- **状态档位缺失**：`decision-to-spec` 的同步状态从「完成 / 部分完成 / 阻塞」三档补齐为四档，增加「不通过」。
- **内容重复**：`changelog-writer` 正文与 `references/changelog-format.md` 重复的两份日志模板和写作规则删除，改为指向参考文件；`repository-docs-bootstrap` 中复述 references 的九条目录角色压缩为三条原则。
- **主入口竞争**：`docs-integrity-audit` 与 `repository-docs-bootstrap` 补齐双向排除句，明确 `adopt-existing` 只补缺失主来源与入口，不做全面审计。

### 新增

- **内容三分判据**：`skill-workflow-orchestrator` 增加 Expert / Activation / Redundant 三分检查表和四条判定要求，精简候选必须逐段给出 Skill 名、行号和归类。
- **决策记录质量条件**：`decision-to-spec` 增加三条最低质量条件，即负向后果不可为空、被否决方案必须写出最强支持理由、记录先于引用。
- **更新日志诚实惯例**：`references/changelog-format.md` 增加「已知问题」「待完成」「刻意不做」三段及其纯文本压缩形式；`changelog-writer` 要求破坏性变更置于版本条目首位并写明迁移动作。
- **审计退出码语义**：`docs-integrity-audit` 增加项目已有检查命令时 0、1、2 三种退出码的解读规则，并规定未运行机械检查时不能写「通过」。

### 技术

- **评测用例规范化**：`evals.json` 的 id 统一为 kebab-case 字符串；`repository-docs-bootstrap` 的七条用例补齐 `files` 字段。
- **元数据清理**：删除 `repository-docs-bootstrap/agents/openai.yaml`。它是十个 Skill 中唯一的 Codex 界面元数据，其余九个没有，保留会造成结构不一致。

### 文件变更

| 文件 | 变更 |
|:-----|:------|
| `README.md` | **重写** — 单页入口，含十个 Skill 选择表、共同原则与安装方式 |
| `.gitignore` | **调整** — 移除已删除路径的忽略规则 |
| `CONTEXT.md` | **删除** — 术语表随仓库结构收敛移除 |
| `CONTRIBUTING.md` | **删除** — 贡献规则由 README 与各 `SKILL.md` 承接 |
| `docs/`（7 个文档与 ADR） | **删除** — 不再随仓库分发 |
| `scripts/validate.ps1` | **删除** — 校验脚本不再随仓库分发 |
| `manifests/recommended.json`、`manifests/all-used.json` | **删除** — 上游来源索引不再随仓库分发 |
| `.github/copilot-instructions.md` | **删除** — 引用已删除的校验脚本 |
| `skills/_shared/references/`（3 个文件） | **删除** — 共享契约改为各 Skill 自包含 |
| `skills/repository-docs-bootstrap/agents/openai.yaml` | **删除** — 唯一的 Codex 界面元数据 |
| `skills/*/SKILL.md` | **调整** — 自包含声明、判定判据、边界句与转交修正 |
| `skills/changelog-writer/references/changelog-format.md` | **调整** — 三段诚实惯例与纯文本压缩形式 |
| `skills/*/evals/evals.json` | **调整** — id 规范与字段补齐 |

### 已知问题

- 无。

### 待完成

- 仍无可执行评测 runner：`evals/` 是评测场景库，执行方式为人工或 Agent 复核，尚无自动回归。

### 刻意不做

- **不引入第三方文档审计脚本**：依赖未在本机验证的运行时，且上游逐 Skill 许可未核实。
- **不把四个 Skill 的报告模板外移到 `references/`**：会改变使用版安装边界，留待结构稳定后单独评估。
- **不新增 Skill**：本次只做收敛与判据补齐，不扩大集合。
- **不删除 `evals/`**：它是每个 Skill 的质量证据，不属于介绍性文档。

---

## v0.6.0 (2026-10-10 12:33)

### 新增

- **仓库文档初始化 Skill**：新增 `repository-docs-bootstrap`，从目标仓库现有文档、目录、配置和 Agent 约定提取事实，生成本地化的文档治理初始化方案与检查清单。
- **MTP 默认治理骨架**：提供 `README.md`、`AGENTS.md`、`CONTEXT.md`、`Docs/当前决策/`、`Docs/ADR/`、`Docs/Research/`、`Docs/工作流/`、`Docs/验证反馈/`、`agents/` 和 `.scratch/` 的建立规则，并把 `records/`、`plans/`、`meetings/`、产品域和证据目录作为按事实启用的扩展。
- **Research 本地命名机制**：要求先从目标仓库建立类别表和主来源映射，再使用稳定类别代号、三位序号和中文主题命名；普通主题与文件名使用中文，产品名、平台名、库名、协议名、API 名和代码符号等专有名词保留原文，并提供 `SYS-001-WinUI窗口透明合成与透明度丢失机制调研.md` 等示例。
- **ADR 与 Agent 工作流参考**：补充中文 ADR 命名、决策边界、`AGENTS.md` 中个人惯用 Skill 路由，以及事实、决定、规格、执行和验收之间的转交规则。
- **票据与证据治理**：提供 `.scratch` 期次/功能目录、中文票据契约、`ready-for-agent` 到 `archived` 的状态机、失败返工、范围调整、封存重启、连续执行授权和跨 Agent 交接规则，并区分自动化、进程/端到端、真实环境和人工证据。
- **隐私边界与初始化评测**：增加私有仓库初始化的脱敏约束，禁止把个人信息、凭据、设备信息、私有业务内容和本机绝对路径写入可发布文档；新增治理骨架、Research 分类和隐私边界评测用例。

### 调整

- **自有 Skill 清单**：纳入 `repository-docs-bootstrap` 后，自有 Skill 从 9 个更新为 10 个，`recommended` 从 43 个更新为 44 个，`all` 从 62 个更新为 63 个。
- **仓库导航与工作流说明**：同步 README、分层清单、安装与更新、Skill 选择、工作流协作、工作流设计哲学、来源与许可及共享维护契约中的 Skill 数量、入口和协作关系。
- **许可证署名**：将版权主体从 `Mo` 更正为 `Morus-Fauston`。

### 文件变更

| 文件 | 变更 |
|:-----|:------|
| `skills/repository-docs-bootstrap/SKILL.md` | **新增** — 仓库文档治理初始化入口 |
| `skills/repository-docs-bootstrap/references/governance-baseline.md` | **新增** — MTP 默认骨架、Research 命名、ADR 和 Agent 工作流参考 |
| `skills/repository-docs-bootstrap/references/reproduction-manifest.md` | **新增** — 文档、票据、证据和扩展模块复现清单 |
| `skills/repository-docs-bootstrap/references/ticket-governance.md` | **新增** — 票据状态、证据和交接基线 |
| `skills/repository-docs-bootstrap/references/bootstrap-checklist.md` | **新增** — 初始化检查清单 |
| `skills/repository-docs-bootstrap/agents/openai.yaml` | **新增** — Skill 入口元数据 |
| `skills/repository-docs-bootstrap/evals/evals.json` | **新增** — Skill 评测用例 |
| `README.md` | **调整** — 纳入第十个自有 Skill 及入口说明 |
| `docs/adr/0001-共享契约与独立Skill.md` | **调整** — 同步自有 Skill 数量 |
| `docs/分层清单.md` | **调整** — 同步三档清单和新增 Skill |
| `docs/安装与更新.md` | **调整** — 同步安装数量和组合说明 |
| `docs/工作流协作.md` | **调整** — 增加文档初始化入口 |
| `docs/工作流设计哲学.md` | **调整** — 同步自有 Skill 总数 |
| `docs/技能选择.md` | **调整** — 增加 `repository-docs-bootstrap` 选择项 |
| `docs/来源与许可.md` | **调整** — 同步自有 Skill 数量 |
| `manifests/all-used.json` | **调整** — 更新可加载 Skill 清单 |
| `LICENSE` | **调整** — 更新版权主体署名 |

---
## v0.5.1 (2026-08-23 04:48)

### 新增

- **上游写作与操作能力**：将 Matt Pocock Skills 的 `loop-me`、`setup-pre-commit`、`wizard`、`writing-beats`、`writing-fragments` 和 `writing-shape` 纳入 `all` 精选来源索引，补齐人工操作向导、提交前检查和写作工作流能力。

### 调整

- **精选集合扩展**：将 `all` 从 56 个可加载 Skill 更新为 62 个，其中上游 Skill 从 47 个增加到 53 个。
- **安装说明同步**：同步三档安装范围中的 `all` 数量，避免安装说明与精选清单不一致。
- **来源说明同步**：扩展 Matt Pocock Skills 的职责描述，覆盖人工操作向导和写作工作流。

### 文件变更表

| 文件 | 变更 |
|:-----|:------|
| `manifests/all-used.json` | 将 6 个 Matt Pocock Skills 纳入 `all` 精选来源索引，并更新上游数量说明 |
| `docs/分层清单.md` | 同步 `all` 的 Skill 数量、明细和排除说明 |
| `docs/安装与更新.md` | 将 `all` 的可加载 Skill 数量从 56 更新为 62 |
| `docs/来源与许可.md` | 补充 Matt Pocock Skills 覆盖人工操作向导和写作工作流 |

---

## v0.5.0 (2026-08-23 03:55)

### 调整

- **上游来源重索引**：重新核对本地上游缓存与两个 manifest 的 Skill 来源，修正 `webapp-testing`、`doc-coauthoring`、`diagnosing-bugs`、`git-guardrails-claude-code` 和 `resolving-merge-conflicts` 的归属，并移除无法核验的 `writing-great-skills` 与未采用的 `wshobson/agents` 来源。
- **Waza 重索引**：将现有 Waza Skill 重新登记为 `check`、`health`、`hunt`、`learn`、`read`、`think`、`ui`、`write`，不新增 Skill 内容。

### 文档

- **文档路径汉化**：将 `docs/` 下现行文档、ADR 和研究文件改为中文文件名，并修复改名后遗留的相对链接。
- **清单同步**：同步 `recommended` 和 `all` 的数量、上游来源、Skill 明细、排除项及安装说明，加入 Huashu Design 和 Waza 的来源说明。
- **本机盘点隔离**：将本机 Agent Skill 盘点文件加入 `.gitignore`，避免机器状态进入版本控制。

### 技术

- **校验增强**：扩展 `validate.ps1` 对本地 Skill、评测文档、manifest JSON、数量和重复来源的检查。
- **评测覆盖**：增加上游路由、证据复用、用户确认和工作流编排场景的评测用例。

### 文件变更表

| 文件 | 变更 |
|:-----|:------|
| `.gitignore` | 更新本机盘点和上游参考文件的忽略规则 |
| `manifests/recommended.json`、`manifests/all-used.json` | 修正上游来源并同步精选清单 |
| `scripts/validate.ps1` | 增强 Skill、评测和 manifest 校验 |
| `docs/` | 汉化文件名、修复链接并同步来源和数量说明 |
| `skills/_shared/references/evidence-status.md` | 增加共享证据状态参考 |
| `skills/*/SKILL.md`、`skills/*/evals/evals.json` | 更新路由、确认规则和评测覆盖 |

---

## v0.4.0 (2026-08-23 01:39)

### 新增

- **上游优先路由**：将本地 Skill 收敛为路由、治理、证据边界和人工确认层，优先调用上游 Skill 执行规格生成、原型制作、代码审查、浏览器验证和实际调研。
  - `decision-to-spec` 在缺少完整功能规格时转交 `to-spec`。
  - `interaction-prototype-to-spec` 默认调用 `ui` 制作视觉原型，复杂状态时补充 `prototype`。
  - `evidence-based-validation` 和 `phase-acceptance` 优先消费 `check`、`code-review`、`webapp-testing` 和项目测试结果。
  - `research-brief` 在用户确认任务书后转交 `research`。
- **上游参考缓存**：增加 `.skills/upstream/` 本机参考目录约定，用于保存官方上游仓库副本；该目录被 Git 忽略，不参与发布和运行时安装。
- **共享工作流契约**：新增工作上下文、证据状态和人工确认门参考文件。
  - 同一 Agent、同一上下文连续调用 Skill 时不要求填写表单。
  - 只有跨 Agent、跨会话或长期复用时，才按需摘要工作背景。
  - 默认不因上下文摘要创建独立过程文件。
- **领域术语和架构记录**：新增工作流领域术语说明和共享契约架构决策记录。

### 架构改进

- **职责分层**：将本地 Skill 与上游执行器明确分层，减少本地 Skill 对通用测试、原型、研究和规格流程的重复实现。
- **验证边界**：压缩 `evidence-based-validation` 和 `phase-acceptance` 中的执行教程，保留验证层选择、证据边界、阶段契约和人工验收判断。
- **交互原型路由**：压缩 `interaction-prototype-to-spec` 的原型实现说明，改为负责交互问题定义、方案比较、用户体验确认和交互契约整理。
- **状态分层**：区分工作项状态、验证项状态和阶段结论，避免将“待人工”“阻塞”和“部分通过”混为同一层级。
- **独立分发**：共享参考文件仅用于维护，不成为单个 Skill 的运行时硬依赖；每个 `SKILL.md` 保留独立运行所需的最小摘要。

### 调整

- **跨 Agent/跨会话上下文**：将原先容易误解为“跨 Skill 交接”的概念改为按需工作上下文摘要。
- **工作编号**：不再要求每个请求生成编号；只有跨 Agent、跨会话或已有 Issue/阶段编号时才使用。
- **评测覆盖**：增加并更新规格生成、验证、原型和阶段验收的跨 Skill 路由与上下文复用场景。
- **安装说明**：补充共享维护参考、上游参考缓存和独立 Skill 安装边界。
- **忽略规则**：忽略本轮生成的研究报告，不忽略整个 `docs/research/` 目录。

### 文件变更表

| 文件 | 变更 |
|:-----|:------|
| `skills/_shared/references/` | **新增** 工作上下文、证据状态和确认门参考 |
| `CONTEXT.md` | **新增** 工作流领域术语说明 |
| `docs/adr/0001-共享契约与独立Skill.md` | **新增** 共享契约与独立分发架构决策 |
| `skills/*/SKILL.md` | 更新上游路由、完成条件、上下文摘要和职责边界 |
| `skills/*/evals/evals.json` | 增加跨 Skill 路由、证据复用和用户确认场景 |
| `docs/工作流设计哲学.md`、`docs/技能选择.md`、`docs/工作流协作.md` | 更新工作流原则、入口选择和协作关系 |
| `docs/安装与更新.md`、`CONTRIBUTING.md` | 更新安装、维护和共享参考规则 |
| `manifests/*.json` | 同步上游来源和精选清单 |
| `.gitignore` | 忽略上游参考缓存和本轮研究报告 |

---

## v0.3.0 (2026-08-15 16:27)

### 新增

- **Skill 工作流重编排**：新增 `skill-workflow-orchestrator`，将已有 Skill 的事实基线转为可确认的主入口、转交、精简与新 Skill 候选方案。
  - 先要求 `skill-workflow-visualizer` 的真实正文分析结果，区分当前事实、历史观察和用户尚未确认的建议。
  - 新 Skill 仅在重复稳定、边界清楚、现有能力无法承接、封装有收益且可评测时进入候选；确认后转交 `skill-creator`。

### 架构改进

- **三层职责分离**：收敛 `skill-workflow-visualizer` 为事实提取、协作图与可选历史聚合信号层；重编排决策由 `skill-workflow-orchestrator` 负责，创建和评测由 `skill-creator` 负责。
- **人工确认边界**：允许基于事实基线直接分析重编排方案；只有更新工作流、安装范围、清单或创建、改造、删除 Skill 时才等待用户确认。

### 调整

- **安装范围一致性**：统一公开安装口径为 9 个自有 Skill、31 个推荐上游 Skill、47 个完整精选上游 Skill，即 `own = 9`、`recommended = 40`、`all = 56`。
- **可移植发布说明**：移除作者本机、共享目录和用户级安装状态描述，将 `all` 明确为可复现的精选来源索引。
- **维护约束**：仓库指令不再写死本地 Skill 数量；验证脚本从实际目录和 manifest 计算并报告三档总数。

### 文件变更表

| 文件 | 变更 |
|:-----|:------|
| `skills/skill-workflow-orchestrator/` | **新增** 重编排 Skill 与三组行为评测 |
| `skills/skill-workflow-visualizer/` | 收敛为事实可视化和历史聚合信号输入层 |
| `README.md`、`CONTRIBUTING.md`、`docs/*.md` | 更新仓库定位、协作边界、安装范围与来源说明 |
| `manifests/all-used.json` | 统一完整精选清单口径并移除机器状态描述 |
| `scripts/validate.ps1`、`.github/copilot-instructions.md` | 从实际数据计算数量，并移除写死的 Skill 数量 |

---

## v0.2.0 (2026-08-14 23:21)

### 新增

- **工作流设计哲学**：新增仓库定位文档，明确八个原创 Skill 的共同原则：从直接问题开始、区分事实/判断/决定、保留人工关口、按证据交付结果，并按职责组合可替换能力。
- **完整安装范围**：将 `all` 从仅列来源升级为可核对的完整上游 Skill 清单，明确 8 个自有加 47 个上游、共 55 个筛选后的可用 Skill。

### 调整

- **安装入口**：README 和安装说明改为先选择 `own`、`recommended` 或 `all`，避免独立 Agent 将复制本仓库 `skills/` 误解为完整安装。
- **推荐组合**：将 `recommended` 扩展为 31 个上游 Skill、共 39 个可加载 Skill，覆盖规划、架构、排错、测试、调研、文档、界面和 Git 操作。
- **筛选边界**：补充 `kill-ai-slop`，保留已安装的 `ppt-master`，并明确排除运行工作区产物和未填写的上游模板，避免残留目录进入安装基线。

### 架构改进

- **主体与参考分离**：明确 `skills/` 下八个原创 Skill 是发布主体；上游清单仅用于补齐、比较或替换相邻职责，不定义本仓库的产品主体或设计哲学。
- **维护约束**：贡献规则要求保持事实、判断与用户决定之间的边界，不能用自动化替代人工确认。

### 文件变更表

| 文件 | 变更 |
|:-----|:------|
| `docs/工作流设计哲学.md` | **新增** 工作流设计哲学、原创 Skill 分工与上游角色说明 |
| `README.md`、`CONTRIBUTING.md` | 明确仓库定位、安装入口与维护边界 |
| `docs/安装与更新.md`、`docs/分层清单.md` | 更新三档数量、完整 Skill 清单和排除规则 |
| `docs/来源与许可.md` | 调整上游来源定位与许可说明 |
| `manifests/recommended.json`、`manifests/all-used.json` | 扩展推荐清单，记录筛选后的 all 基线与排除项 |

---

## v0.1.0 (2026-08-14 22:05)

### 新增

- **原创 Skill 套件**：发布八个中文优先的 Agent Skills，分别覆盖决策同步、文档完整性、单改动验证、交互原型收敛、阶段验收、调研任务书、版本记录和工作流可视化。
- **双更新日志工作流**：提供 `changelog-writer`，同步起草详细 Markdown 与压缩纯文本记录，并把版本、文本、Git 动作与暂存范围收敛到一次人工确认。

### 架构改进

- **职责边界**：将 Skill 设计为可独立分发的最小工作流单元，明确已确认决定、未决方案、实际调研、验证证据和阶段交付之间的转交条件。
- **人工关口**：对正式文档写入、外部调研采纳和 Git 提交/推送保留用户确认，避免把推断自动升级为项目决定。
- **多 Agent 分发**：采用内容可移植的 Skill 目录，而非绑定特定 Agent 的安装脚本；默认安装使用版，维护和评测时才保留完整目录。

### 技术

- **版本规范**：更新日志采用双文件策略与标准 SemVer，支持 `alpha`、`beta`、`rc` 预发布标识，Git 标签可使用 `v` 前缀。
- **结构校验**：新增 PowerShell 验证脚本，校验八个 Skill 的 frontmatter、评测文档和上游来源索引，并以 UTF-8 读取中文 JSON。

### 文档

- **公开文档**：补充 Skill 选择、协作工作流、安装更新、三档精选及来源与许可边界说明。
- **上游搭配**：记录 Matt Pocock Skills 的 `grill-with-docs` 与 `research` 为推荐搭配，而非硬依赖；不再重新分发第三方 Skill 正文。

### 文件变更表

| 文件 | 变更 |
|:-----|:------|
| `skills/` | **新增** 八个原创 Skill、评测资料及更新日志格式参考 |
| `docs/` | **新增** 选择、工作流、安装、精选和来源边界文档 |
| `manifests/` | **新增** 推荐与历史上游来源索引 |
| `scripts/validate.ps1` | **新增** Skill、评测和索引结构校验 |
| `README.md`、`CONTRIBUTING.md`、`.github/copilot-instructions.md` | **新增** 入口、贡献与维护约束 |
