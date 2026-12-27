# 参考工程笔记

这里放网上现成工程的拆解结果，命名 `refs/<仓库名>.md`。每份笔记按 `workflow/约定.md` 的五项规范写：来源与热度、技术栈、目录结构、可复用点、许可证。

## 已核实的候选参考工程（2026-12-27 通过 GitHub 搜索）

| 仓库 | Stars | 技术栈 | 许可证 | 适合参考什么 |
|---|---|---|---|---|
| `Kiranism/next-shadcn-dashboard-starter` | 7416 | Next.js 16 + shadcn/ui + Tailwind v4 + TS | MIT | 功能完整、有 cleanup 脚本、自带 AGENTS.md，最适合工具台上手 |
| `devias-io/material-kit-react` | 5572 | React + MUI | 见仓库 LICENSE | 经典后台组件与布局范式 |
| `akveo/ngx-admin` | 25650 | Angular 10+ | 见仓库 LICENSE | 组件最全，但技术栈偏重 |

首份定时摘要 `workflow/digest.md` 已经对第一个工程做了拆解，可直接作为模板。

## 复用原则

先读 LICENSE 再动手：MIT / Apache-2.0 可以借鉴并保留署名，不要整包照搬；GPL 系要留意传染性条款。Agent 的任务是结构化改造与交叉校验，不是把别人的工程原封不动交上来。
