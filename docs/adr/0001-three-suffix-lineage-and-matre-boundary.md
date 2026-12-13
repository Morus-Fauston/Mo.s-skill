# 采用三后缀血统命名并将 `-mat` 专版解耦为面向 Matre 的协议中立契约

> 状态：其中维护 `-mat` 专版与 `For MAT` 清单的部分已被 [ADR-0004](0004-retire-mat-skills-and-converge-to-personal-lineage.md) 替代；无后缀原创与 `-mos` 个人通用改写的血统命名规则继续有效。

初代 `MAT` 单体工作台封仓并转向模块化南桥底座 `Matre`（`MAT:RE`）后，本仓库决定统一执行「无后缀原创 / `-mos` 个人通用改写 / `-mat` 编排职责专版」三后缀命名铁律（将历史异形目录迁移为 `handoff-mat`、`changelog-writer-mat`、`hunt-mat`），并将 `-mat` 正文维持在协议中立的职责、证据与红线契约层，不在 Skill 仓库内捆绑特定宿主的运行时 Hook 脚本或硬编码单体工作台路径。这样既彻底消除了 `hunt` 等同名覆盖隐患、防止编排限制污染个人日常推荐集，又能在 `Matre` 各模块逐步落地前先行锁死交接冒烟、基线规范锁定与 Worktree 隔离纪律，代价是接入 `Matre` 运行时仍需单独完成工具映射与确定性拦截层验证。
