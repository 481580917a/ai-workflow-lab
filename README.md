# ai-workflow-lab

WorkBuddy 与 DeepSeek Harness（`dsh`）的练手沙盒。目标不是交付生产项目，而是把「参考工程 → 拆解笔记 → 工具台小实验 → 审查留痕」这条链条跑通、看清每一步。

本地工作副本：`D:\ai-workflow-lab`
GitHub 仓库：`481580917a/ai-workflow-lab`（公开）

## 三个目录

- `workflow/`：约定、定时摘要、复现指南、运行记录
- `refs/`：网上现成工程的拆解笔记（技术栈、目录结构、可复用点、许可证）
- `sandbox/`：工具台网页小实验，每次一个子目录

## 分工

WorkBuddy 负责搜参考工程、写笔记、定时汇总、审查 PR；`dsh` 负责在本地工作区把实验跑起来、改代码、提 PR。两边不直接通信，靠本仓库的 Issue、PR 与文件交接。

- 约定见 `workflow/约定.md`（唯一权威，含组织纪律与 Lessons）
- **核心能力：找相似工程**见 `workflow/找参考工程.md`
- 从零复现见 `workflow/复现指南.md`
- 第一条定时流的真实产出见 `workflow/digest.md`
