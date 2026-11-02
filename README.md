# AI Agent Skills

当前安装的技能，按用途分组。目录与 `.skill-lock.json` 对齐，只收录 `skills/` 里实际存在的技能。

---

## 技能目录

### 内容采集与写作

| 技能 | 说明 |
| --- | --- |
| `baoyu-format-markdown` | 格式化纯文本或 Markdown，补齐 frontmatter、标题、摘要、加粗、列表和代码块 |
| `baoyu-markdown-to-html` | 把 Markdown 转成微信兼容的主题 HTML，支持代码高亮、公式、Mermaid、PlantUML、脚注和底部引用 |
| `baoyu-url-to-markdown` | 用 Chrome CDP 抓取任意 URL 并转为 Markdown，内置 X/Twitter、YouTube、Hacker News 等适配器 |
| `humanizer` | 改写 AI 腔文本并保留原意，处理套话、对比句式、破折号堆砌和营销用语 |

### 图像生成

| 技能 | 说明 |
| --- | --- |
| `baoyu-article-illustrator` | 分析文章结构并标出配图位置，按类型、风格、配色生成插图 |
| `baoyu-cover-image` | 生成文章封面。五个维度（类型、配色、渲染、文字、氛围），11 套配色和 7 种渲染，支持 2.35:1、16:9、1:1 |
| `baoyu-xhs-images` | 生成社交图卡。12 种视觉风格、8 种布局、3 套配色，把内容拆成 1–10 张卡片 |
| `canvas-design` | 按设计哲学做原创海报和静态视觉，输出 PNG 或 PDF |

### 设计与界面

| 技能 | 说明 |
| --- | --- |
| `claude-dashboard` | 用 CSV、TSV 或 JSON 做本地数据看板，每项数字可追溯来源，在内置编辑器里打开 |
| `claude-design` | 以 Design canvas 格式做多画板设计稿，可并排查看、改文案和微调 |
| `claude-design-system` | 维护本地设计系统：tokens、品牌手册、组件预览、字体和资产 |
| `claude-slides` | 做可编辑幻灯片，支持演示、改字、拖拽，并导出 PDF、HTML 或 PPTX |
| `impeccable` | 设计、审查和打磨前端界面，覆盖层级、排版、色彩、动效、可访问性和响应式 |
| `vercel-react-best-practices` | React 与 Next.js 性能实践，用于编写、审查和重构组件、数据请求与打包 |

### 浏览器

| 技能 | 说明 |
| --- | --- |
| `ego-browser` | 用 ego-lite 打开网站、填表、点击、截图、提取数据，并做 Web 应用测试 |

### 工作区与运维

| 技能 | 说明 |
| --- | --- |
| `dirs-submit` | `ship` CLI，封装 aidirs.org 和 backlinkdirs.com 的登录、预览、提交与自更新 |
| `domain-handler` | 用 Spaceship API 查询或注册域名，并把域名接入 Cloudflare |
| `gog` | Google Workspace CLI，覆盖 Gmail、Calendar、Drive、Contacts、Sheets 和 Docs |
| `mkfast-env-init` | 初始化 mkfast-template 及其 fork 的环境变量 |
