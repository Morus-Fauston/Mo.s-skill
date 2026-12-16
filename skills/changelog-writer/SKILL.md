---
name: changelog-writer
description: >
  根据 Git 事实起草详细 CHANGELOG.md 与精简 CHANGELOG.txt，并执行已确认的版本记录和 Git 动作。
  用于明确要写更新日志、记录版本改动或按项目发布流程提交版本的请求；普通修改总结、状态询问、
  单纯提交代码或泛指“记录一下”不触发。未确认的草稿和提交范围不能进入写入或提交。
---

# 更新日志与版本记录

分析上一版本以来的 Git 改动，同源起草详细 `CHANGELOG.md` 与精简 `CHANGELOG.txt`，再按用户明确确认或有效阶段预授权执行写盘、提交或推送。

## 硬边界与完成条件（不可越红线）

- **未确认严禁落盘，有效预授权按规直通**：默认内存起草；**已具备明确有效的同任务确认或阶段预授权（如长程 `/goal` 已锁定版本递增序列、自有提交范围边界与分支动作的一票一提交）时，核对范围无越界且已批文件无未审实质变化后直接按规执行**。无有效授权或越界时必须停在 `awaiting-user`，**严禁先行写盘、暂存、提交或推送**（控件默认值不算授权）。
- **严禁整体暂存与夹带**：**严禁运行 `git add -A`、`git add .` 或任何整树暂存命令**；必须逐路径暂存获准文件，若索引混入未批准改动立即停提，且不擅自清空他人既有暂存。
- **公开克隆脱敏、路径泛化与去审阅回执**：起草前必读 `.gitignore` 做**公开克隆视角过滤**——命中 `.gitignore` 的私有路径、未入库脚本、私有目录内编号（如私有 `ADR-xx`、`GOV-xx`、内部票号）及未公开论文／预案标题一律转为公开行为描述或剥离；主机路径**强制泛化为 `%USERPROFILE%`、`$HOME`、`<temp>` 或仓库公开相对路径**；**严禁塞入会话状态、`R02 APPROVE`／`0 Blocking` 等内部审阅回执或子代理 ID**。
- **双日志同源与提交后逐字读回铁律**：项目专属规则优先；否则两份文件同源更新，`CHANGELOG.txt` 新版本完整区块通过 `git commit -F <utf8-file>` 原样作提交信息（禁改已发历史、禁拼前后缀或 Conventional Commit 标签），**提交后必跑 `git log -1 --format=%B` 逐字读回核对一致并确认 `git status --short` 零夹带残留**（本仓支持 `python -B scripts/workflow_eval.py check-changelog . --verify-head` 一键核验）。
- **停止判据**：仅审草稿时交稿即停；选“不写入日志”时不写不提；选“只写日志”时写完即停。同会话续做不输出冗余交接表。

## 工作流程

### 1. 收集改动与公开克隆过滤

先读根及子目录 `.gitignore`（及项目专属日志规范如 `Docs/Changelog规则.md`），再取当前目标分支对应的上一版本标签或最后一次改日志的提交作基线（不盲选他分支标签）：

```bash
cat .gitignore
git log -1 --format="%H" -- CHANGELOG.md CHANGELOG.txt
git diff --stat <base>..HEAD
git log --oneline <base>..HEAD
git status --short
git diff --stat
git diff --cached --stat
```

结合真实入库 diff 与设计动机按“修复 / 新增 / 调整 / 架构改进 / 体验优化 / 文档 / 技术”归类，过滤一切外部 `git clone` 读者不可见的私有路径、编号与预案名。

### 2. 起草双日志与三零脱敏自检

按项目规则或 SemVer 建议版本号（纯文档／内部重构不必然发版；破坏性变更置顶写明迁移方式）。读取 [格式规范](references/changelog-format.md)，用系统当前时间 `YYYY-MM-DD HH:mm` 按**实际影响**同源展开：
- **`CHANGELOG.md` 影响分级**：先写可观察变化，影响使用／开发／升级判断的触发条件、做法、实测结果或限制按需补充；工具能力、诊断入口、算法或测试基建按实际价值写清（新增检测能力点明用途）；**“一句简短概括”仅限常规验证摘要**（剥离审阅回执口令、精确字节数与细碎用例数）。
- **`CHANGELOG.txt` 保真压缩**：同步保留**足以改变结论的触发条件、迁移要求、反方向性能／资源退化与未验证边界**（防只读 TXT 误判为无代价单向提速或全覆盖；多项拆 `  - ` 子要点分行，单行 `<= 200` 字）。只引可公开且有可比基线的数据，测试调整不写成产品修复，构建通过不写成真机可用。
- **三零自检**：确认草稿①零本机盘符用户路径、②零 `.gitignore` 私有路径／编号／未公开预案、③零会话状态／审阅回执。

### 3. 确认或复用有效预授权

有效同任务确认或阶段预授权未越界且已批文件无实质变化时（无关未提交文件变化不废止原批准）直入第 4 步；否则展示两份草稿与版本建议，一次性收集四项决定：**①版本号、②草稿确认／修改／不写、③提交并推送／只写日志／提交不推送、④全部提交（附完整清单供删减）／仅已复核文件／暂不提交**。

### 4. 写盘、逐路径提交与读回校验

1. 在 `CHANGELOG.md`（`# Changelog` 下置顶）与 `CHANGELOG.txt` 顶部写入获准条目（仓库含 `scripts/workflow_eval.py` 时可先跑 `python -B scripts/workflow_eval.py check-changelog .` 静态核验脱敏与行宽）。
2. 需提交时展示最终清单，逐路径暂存并以 UTF-8 文件原样提交后读回校验：

```bash
git add -- CHANGELOG.md CHANGELOG.txt <reviewed-path-1> <reviewed-path-2>
git diff --cached --check
git commit -F <utf8-message-file>
git log -1 --format="%H %P"
git log -1 --format="%B"
git status --short
```

3. 逐字核对 `git log -1 --format="%B"` 与 `CHANGELOG.txt` 顶块一致（仅容末尾换行）且索引无残留（或跑 `python -B scripts/workflow_eval.py check-changelog . --verify-head`）；仅明确获准推送时执行 `git push` 并核对远端 SHA。基线后无改动时不建空条目；首次发版自动初始化双文件；含合并提交或大改动集聚焦最终可感知影响。
