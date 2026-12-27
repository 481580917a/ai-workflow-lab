# 参考工程：doocs/md（微信 Markdown 编辑器）

本笔记按 `workflow/约定.md` 五要素 + `workflow/找参考工程.md` 第 4 步生成，所有判断附 `owner/repo:path` 或 `file:line` 证据。

## 1. 来源与热度

- 仓库：`doocs/md`（https://github.com/doocs/md）
- Stars：13675，Forks：2266，open issues：11
- 最近更新：2026-12-26（近 5 条提交全在 12-26，维护活跃）
- 许可证：**WTFPL v2**（`LICENSE:1-5`，"You just DO WHAT THE FUCK YOU WANT TO"），借鉴与商用几乎无限制，建议仍保留作者署名
- 检索依据：`topic:markdown-editor stars:>1000`（2026-12-27 实搜）

## 2. 技术栈与版本

- 主应用：Vue 3 + Vite 8 + Tailwind CSS 4 + TypeScript（根 `package.json:1-10`、`AGENTS.md:15-24`）
- 核心渲染：`marked` 封装在 `@md/core`，配 `isomorphic-dompurify` 净化、`juice` 内联 CSS（`AGENTS.md:44-51`）
- 工程形态：pnpm monorepo，Node `>=22.22.2`（根 `package.json:15-17`）
- 附带形态：VS Code 扩展、浏览器扩展、uTools、CLI、MCP Server、**DeepSeek Harness 插件**（`AGENTS.md:18-27` 的 `apps/dsh`）

## 3. 目录结构与关键文件作用

- `packages/core`（`@md/core`）：Markdown 渲染引擎与扩展、主题 CSS 变量（`AGENTS.md:22`、`AGENTS.md:48-49`）
- `packages/shared`（`@md/shared`）：共享配置、主题 CSS 文件（`AGENTS.md:23`、`AGENTS.md:57-59`）
- `apps/web`（`@md/web`）：主应用，Pinia store 按领域拆分为 `useEditorStore` / `useThemeStore` / `useUIStore` 等（`AGENTS.md:64-66`）
- `apps/dsh`（`@doocs/dsh-md`）：DeepSeek Harness 侧边栏插件，暴露 `md_wechat_render`（`AGENTS.md:26`）
- `AGENTS.md`、`CLAUDE.md`、`.agents/skills/`：面向编码 Agent 的入口与可复用技能（`AGENTS.md:1-3`、`AGENTS.md:94-103`）

## 4. 可借鉴点（每条带出处）

1. **渲染 → 净化 → 主题变量 → 输出 的分层管线**：`AGENTS.md:44-51` 写明「marked 扩展 → `sanitizeHtml` 净化 → 主题注入 CSS 变量 → 复制时内联 CSS」。单文件 Markdown 工具台至少应保留「净化」这一步，避免直接把 Markdown 转出的 HTML 塞进 DOM 造成 XSS。
2. **主题走 CSS 变量**：`AGENTS.md:48-49`「主题系统注入 CSS 变量」、`AGENTS.md:57-59`「主题 CSS 文件」。与 `workflow/digest.md:33` 一致，第二轮继续沿用 `:root` 变量 + 暗色覆写。
3. **本地草稿自动保存 + 文件导入导出**：`README.md:33-38` 的功能清单。这是工具台区别于一次性脚本的核心体验，单文件版可用 `localStorage` 实现自动保存。
4. **面向 Agent 的单一权威入口**：`AGENTS.md:1-3` 提供统一入口，技能放 `.agents/skills/` 并用符号链接分发（`AGENTS.md:94-97`）。与我们 `workflow/约定.md:第五节` 思路一致，验证了这套做法的通用性。

## 5. 别抄的部分

- **13 种图床、云同步、计费、AI 助手、9 种语言、AI 视频创作**：`README.md:40-64`；远超单文件练手范围，且需要密钥与后端（`apps/api`，`AGENTS.md:27`）。
- **pnpm monorepo + 10 种打包形态**：`AGENTS.md:15-36`（Chrome/Firefox/uTools/VSCode/CLI/MCP/Docker/Cloudflare Workers）。练手阶段只需一个 `index.html`。
- **多端 i18n 九语言同步约束**：`AGENTS.md:68-80`，会拖慢最小实现。

## 6. 候选对比

| 候选 | Stars | 功能相似度 | 维护活跃度 | 可复用性 | 许可 | 结论 |
|---|---|---|---|---|---|---|
| `doocs/md` | 13675 | 高（左写右渲染、主题、导入导出） | 高（12-26 多次提交，11 issues） | 中高（渲染管线与 AGENTS.md 清晰，但 monorepo 重） | WTFPL | **Top 1，深读** |
| `Vanessa219/vditor` | 11494 | 高（分屏预览 + 即时渲染 + WYSIWYG） | 高（12-27 更新，13 issues） | 中（编辑器组件库，非成品工具台） | 未深读 | Top 2，交互参考 |
| `pandao/editor.md` | 14304 | 中（经典可嵌入编辑器） | 低（2015 起，578 issues） | 低（依赖 jQuery） | 未深读 | 落选，技术栈过旧 |

## 7. 给实现阶段的边界

单文件 `sandbox/markdown-editor/index.html`，不装依赖、不联网。实现「左栏写 Markdown → 右栏实时预览 → 自动存草稿 → 导出 HTML/MD」，借鉴上面第 1–3 条；不得引入图床、云同步、AI 或外部 CDN。每行借鉴判断保留出处，PR 正文按第一轮格式填写。
