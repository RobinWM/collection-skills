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
| `impeccable` | 设计、审查和打磨前端界面，覆盖层级、排版、色彩、动效、可访问性和响应式 |
| `vercel-react-best-practices` | React 与 Next.js 性能实践，用于编写、审查和重构组件、数据请求与打包 |

### 代码审查

| 技能 | 说明 |
| --- | --- |
| `code-review` | 从指定基点（commit、分支、tag）出发，按「规范」和「需求」两条轴并行审查改动 |
| `code-review-skill` | 覆盖 20+ 语言与框架的代码审查指南，含架构、性能、安全和常见 bug 检查 |

### TanStack 开发

| 技能 | 说明 |
| --- | --- |
| `tanstack-integration-best-practices` | Query、Router、Start 三者的集成实践，含全栈数据流、SSR 与缓存协同 |
| `tanstack-query-best-practices` | TanStack Query（React Query）数据获取、缓存、变更与服务端状态管理实践 |
| `tanstack-router-best-practices` | TanStack Router 的类型安全路由、数据加载、搜索参数与导航实践 |
| `tanstack-start-best-practices` | TanStack Start 全栈实践，覆盖 server functions、中间件、SSR、认证与部署 |

### 工程规划与设计

| 技能 | 说明 |
| --- | --- |
| `ask-matt` | 按当前情境路由到本仓库合适的技能或流程 |
| `codebase-design` | 深模块设计词汇：接口、接缝、可测试性与 AI 可导航性 |
| `domain-modeling` | 建立并打磨领域模型，维护 GLOSSARY.md 和 ADR |
| `grilling` | 对计划、决策或想法做连续追问式压力测试 |
| `grill-me` | 通过连续追问打磨计划或设计 |
| `grill-with-docs` | 连续追问打磨设计，同时产出 ADR 和术语表 |
| `improve-codebase-architecture` | 扫描代码库中的深模块机会，生成 HTML 报告并逐项讨论 |
| `prototype` | 搭一次性原型验证设计问题，如状态模型或界面 |
| `research` | 基于高可信一手资料调研，把结论写成 Markdown 存入仓库 |

### 工程流程

| 技能 | 说明 |
| --- | --- |
| `setup-matt-pocock-skills` | 首次使用前配置仓库的 issue tracker、triage 标签和领域文档结构 |
| `to-spec` | 把当前对话整理成 spec 并发布到项目 issue tracker |
| `to-tickets` | 把计划或 spec 拆成带阻塞关系的 tracer-bullet 工单并发布 |
| `implement` | 按 spec 或工单实现功能 |
| `implement-spec` | 把 /to-spec 和 /to-tickets 的产出落地成代码 |
| `triage` | 按状态机处理 issue 和外部 PR：分类、验证、追问，并写 agent-ready brief |
| `wayfinder` | 把超出单次会话的大块工作规划成决策地图，逐个解决 |
| `handoff` | 把当前对话压缩成交接文档，供其他 agent 接手 |
| `wizard` | 生成交互式 bash 向导，带人完成只有人能做的步骤 |
| `pr` | 撰写 PR 描述 |
| `retro` | 对一次编码会话做回顾 |

### 文档与沟通

| 技能 | 说明 |
| --- | --- |
| `to-questionnaire` | 把无法独立决定的问题转成问卷，交给他人填写 |
| `wait-what` | 当上条消息没被理解时，换种方式重新讲一遍 |
| `writing-for-agents` | 编写面向 agent 的文档，如技能、AGENTS.md、CLAUDE.md |

### 开发与调试

| 技能 | 说明 |
| --- | --- |
| `tdd` | 测试驱动开发，按 red-green-refactor 构建功能或修 bug |
| `diagnosing-bugs` | 难 bug 和性能回归的诊断循环 |
| `teach` | 在工作区内教授新的技能或概念 |

### 浏览器

| 技能 | 说明 |
| --- | --- |
| `ego-browser` | 用 ego-lite 打开网站、填表、点击、截图、提取数据，并做 Web 应用测试 |

### 工作区与运维

| 技能 | 说明 |
| --- | --- |
| `dirs-submit` | `ship` CLI，封装 aidirs.org 和 backlinkdirs.com 的登录、预览、提交与自更新 |
| `domain-handler` | 用 Spaceship API 查询或注册域名，并把域名接入 Cloudflare |
| `mkfast-env-init` | 初始化 mkfast-template 及其 fork 的环境变量 |
