# code-review-mos：来源与改写说明

本目录是 Mo.s-Skill 维护的个人通用定向改写，不是上游原版或其官方发布。

- [Matt Pocock Skills / code-review](<https://github.com/mattpocock/skills/blob/5b15a47f2d7150f545fbcacbfe381787fc0230dc/skills/engineering/code-review/SKILL.md>)，本次参考版本 `5b15a47f2d7150f545fbcacbfe381787fc0230dc`。

改写日期：2026-12-08。主要变化：移除 `/setup-matt-pocock-skills` 外部 tracker 强依赖与限 400 字的双碎片子代理拆审，吸收多期工程实战收尾双审规范，升级为“1 个全新上下文五项代码契约整审子代理（含基线规范锁定、反做题式硬编码特判与测试零减覆盖）＋ 按需 1 个全新上下文亲自读原图视觉审阅子代理”，默认显式继承主力模型（`Model: "inherit"`），强制 `Blocking`／`Advisory` 分级与原审阅子代理会话定向返修复核（防抽卡重审），并补充无子代理宿主的诚实自查降级声明。

保留上游 Matt Pocock 的 MIT 版权与许可，完整条款见 [LICENSE](LICENSE)。本仓库新增的改写部分沿根 MIT 许可；源许可声明不能在单独分发时省略。

使用版分发须携带正文、此来源说明、许可文件以及正文实际引用的资源。上游链接只用于来源追溯，不是运行时依赖；本地参考缓存不随包分发，也不需要用户具有维护者的本机路径。
