# 参考工程定时摘要

- 生成日期：2026-12-27
- 数据来源：`Kiranism/next-shadcn-dashboard-starter`（GitHub 连接器实读 README.md 与最近 5 条 commit）
- 生成者：WorkBuddy（第一条定时流的手工首跑）

## 1. 工程概况

MIT 协议的免费开源后台/工具台模板，约 7.4k stars。定位不是静态演示 UI，而是功能可运行的骨架：表格有真实的搜索、筛选、排序、分页，表单有 Zod 校验与缓存失效，登录/组织/计费端到端可用。

## 2. 技术栈

Next.js 16（App Router）、React 19、TypeScript、Tailwind CSS v4、shadcn/ui（基于 Base UI）、Clerk（认证与组织）、TanStack React Query + TanStack Form、Zod、nuqs（URL 状态）、Zustand、Recharts、OxLint/Oxfmt。

## 3. 值得借鉴的三点

1. **按功能分目录**：`src/features/` 下每个功能自带页面、表单、表格与 schema，加新工具时不用翻全局组件。
2. **内置 cleanup 脚本**：`bun run cleanup --list` 查看可裁剪模块，`bun run cleanup kanban chat` 一键删掉不需要的演示功能，避免留下大量死代码。
3. **面向 Agent 的约定文件**：仓库自带 `AGENTS.md`、`CLAUDE.md` 和 Claude Code skill，告诉编码 Agent 该按什么套路加页面、表格、表单。这是「让 Agent 参考现成工程」最直接的范式。

## 4. 近期提交（2026-12-07 至 2026-12-20）

| 日期 | 提交 | 要点 |
|---|---|---|
| 12-20 | `fix(sidebar)` | 折叠侧栏图标轨的分组菜单标题去掉图标与子项计数，统一菜单样式 |
| 12-08 | `feat(states)` | 基于 shadcn Empty 补齐 404/403/500/维护页与空状态 |
| 12-08 | `feat(settings)` | 新增设置页（资料、账户、外观、通知四个子页） |
| 12-07 | `fix(notifications)` | 修复主题对比度：原配色在部分主题下只有 1.34:1，改用 `sidebar-primary` 后全主题 ≥4.2:1 |
| 12-07 | `feat(overview)` | 概览页改为 bento 布局，配色全部走主题 token（`--chart-1..5` 等） |

## 5. 对工具台开发的启发

- 配色统一走主题变量，不要写死颜色，换主题才不会崩
- 空状态、错误页、重试与错误 ID 是最容易漏掉、也最该从成熟工程照搬的部分
- 借鉴时保留 MIT 署名，不整包照搬；本地运行需 `bun install` 并按 `env.example.txt` 配置环境变量
