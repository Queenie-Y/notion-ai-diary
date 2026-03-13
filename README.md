# Notion AI 日记 / Notion AI Diary

> 先把一天留下来，等意义慢慢浮现。  
> Save the day first. Let meaning arrive later.

## 中文版

这是一个可复用的 skill，用来把 AI 的写作能力引入 Notion 日记，让记录变得更自然，也更轻盈。

你只需要给出当天的对话、工作痕迹或一句总结，它就会把这些整理成一篇结构化的日记，落进 Notion，替你把时间存下来。

### 你会得到什么

- 在 Notion 数据库中为指定日期创建或更新一篇日记
- 动态读取 Notion 实时 schema，而不是假设固定字段名
- 映射常见日记字段，例如标题、日期、产出、阻塞、复盘和下一步计划
- 按用户偏好的语气生成正文
- 首次使用会询问是否有图片 API；有则配置后默认每次日记生成封面
- 若首次没有图片 API，则进入 deferred 模式，日常记日记不反复打扰配置
- 默认封面主角为皮克斯风可爱兔子（穿龙虾外壳），场景与当日总结关键词关联
- 当 Notion 文件字段无法直接上传时，将封面图嵌入正文
- 若当天无有效互动内容，自动使用俏皮 fallback：`今天摸鱼啦，还没干什么呢～`

### 为什么做它

记录并不总是为了立刻得出结论。有些日子只是被轻轻放下，像给时间留一张底片。在 AI 时代，我们越来越快地产生内容，也越来越容易遗失自己真正经历过的东西。把一天写下来，不只是整理任务，更像为存在留下证据，让那些当下还说不清的情绪、选择和努力，留给未来慢慢显影，等意义自己浮现出来。这个项目想做的，就是把这种记录变得足够轻、足够自然，让人愿意长期把时间留下来。

### 仓库里有什么

```text
skills/notion-ai-diary/
  SKILL.md                       Codex 的核心流程说明
  agents/openai.yaml             Skill 元数据
  references/config-template.md  通用日记字段与 schema 示例
  references/prompt-patterns.md  正文模板与图片 prompt 模板
  scripts/generate_cover_image.py
                                 可选的封面图生成脚本
```

### 从零开始（先接 Notion MCP）

#### 1. 配置 Notion MCP

编辑 `~/.codex/config.toml`，加入：

```toml
[mcp_servers.notion]
url = "https://mcp.notion.com/mcp"
```

#### 2. 完成 Notion OAuth 登录

在终端执行：

```bash
codex mcp login notion
```

按提示在浏览器完成授权。

#### 3. 验证 Notion 连接是否可用

在 Codex 对话里发一条验证指令，例如：

```text
帮我 fetch 这个 Notion 页面：https://www.notion.so/xxxx
```

能正常返回页面或数据库内容，就说明 MCP 已连通。

#### 4. 准备日记数据库（首次一次性）

如果你还没有日记数据库，让 agent 按 `skills/notion-ai-diary/references/config-template.md` 的 minimal 或 recommended schema 创建一个。  
如果你已有数据库，先 fetch 数据库并确认 data source id 和字段名。

#### 5. 启用 skill

将 `skills/notion-ai-diary` 放到可被 Codex 使用的 skills 路径，或在当前仓库中直接引用。

#### 6. 首次运行时的图片分支

首次使用会问你是否有图片 API。

如果有，建议当场配置：

```bash
export OPENAI_API_KEY="..."
export OPENAI_BASE_URL="https://api.openai.com/v1"
export OPENAI_IMAGE_MODEL="gpt-image-1"
```

此时进入 `always_on`，后续默认每篇日记都会生成封面。  
如果暂时没有，则进入 `deferred`，日常写日记不会反复催你配置图片 API。  
可直接参考 `skills/notion-ai-diary/.env.example`。

#### 7. 写下第一条日记

对 agent 说：

```text
使用 $notion-ai-diary 写今天的日记，并保存到我的 Notion 日记数据库。
先 fetch schema 再映射字段；若今天已有页面则更新，没有则创建。
```

#### 8. 回看是否写入成功

让 agent 回读刚写入的页面，检查：

1. 标题和日期是否正确
2. 关键字段是否写入
3. 正文结构是否符合预期
4. 封面图策略是否符合当前模式（always_on 或 deferred）

#### 9. 之后每天怎么用

之后每天只需一句话触发。  
如果当天无有效互动，skill 会自动使用俏皮 fallback：`今天摸鱼啦，还没干什么呢～`。

### 这条链路怎么工作

1. 读取目标 Notion 数据库或 data source
2. 发现实时 schema 并映射到日记字段
3. 搜索目标日期是否已有日记
4. 创建或更新页面
5. 写入日记正文
6. 可选生成并附加或嵌入封面图
7. 在需要确认结果时重新读取保存后的页面

### Agent 兼容性

本仓库中的打包形式是一个 Codex skill。

但这套工作流本身并不依赖 Codex：

- Codex 可以直接使用这个 skill
- Claude 或其他 agent 也可以通过阅读 `skills/notion-ai-diary` 里的文件，按同样流程执行

### 目前的边界

- Notion 的文件字段通常需要真实上传后的文件 ID，因此外部图片链接很多时候只能嵌入正文，不能直接写入文件字段
- 这个 skill 依赖实时 schema 发现，因此如果数据库字段设计比较特殊，可能需要做少量映射调整
- 本仓库在 `skills/notion-ai-diary` 之外可能仍包含一些本地实验文件；真正可复用的核心产物是这个 skill 文件夹本身

### 接下来还能长出什么

- 增加一个用于图片生成的 `.env.example`
- 增加一个最小可运行示例，演示如何接入一个示例 Notion 数据库
- 如果你想让开源包更干净，可以把这个 skill 单独拆成一个仓库

---

## English

This is a reusable skill for writing AI-assisted daily diaries into Notion.

The goal is not just to automate another workflow. The goal is to make recording a day feel light enough that people keep doing it. Give it a conversation recap, a work trace, or a short end-of-day summary, and it turns that material into a structured Notion entry that helps save time as something visible and revisitable.

### What You Get

- Creates or updates a diary entry for a given date in a Notion database
- Discovers the live Notion schema instead of assuming fixed property names
- Maps common diary fields such as title, date, outputs, blockers, reflection, and next steps
- Writes the page body in the user's preferred voice
- On first run, asks whether image API is available and configures cover behavior
- If image API is available, defaults to generating a cover on every diary run
- If image API is not available, enters deferred mode and avoids repeated setup prompts
- Uses a default mascot prompt: Pixar-style cute rabbit in a lobster shell, with scenes tied to daily summary keywords
- Embeds the cover image in the diary body when direct Notion file uploads are not available
- Uses a playful no-activity fallback when no meaningful work interaction exists: `今天摸鱼啦，还没干什么呢～`

### Why This Exists

Not every record is meant to explain itself immediately. Some days are simply set down gently, like leaving a negative for time to develop. In the AI era, we produce more content than ever, yet it is easier than ever to lose track of what we actually lived through. Writing a day down is not only about organizing tasks. It is also a way to leave evidence that we were here, and to give our choices, effort, and unfinished feelings a place to remain until their meaning slowly comes into view. This project exists to make that kind of record light enough, natural enough, and repeatable enough that people will keep saving their time.

### What's in the Repo

```text
skills/notion-ai-diary/
  SKILL.md                       Core workflow for Codex
  agents/openai.yaml             Skill metadata
  references/config-template.md  Canonical diary fields and schema examples
  references/prompt-patterns.md  Body templates and image prompt patterns
  scripts/generate_cover_image.py
                                 Optional cover image generator
```

### Start from Zero (Beginning with Notion MCP)

#### 1. Configure Notion MCP

Edit `~/.codex/config.toml`:

```toml
[mcp_servers.notion]
url = "https://mcp.notion.com/mcp"
```

#### 2. Complete Notion OAuth login

Run:

```bash
codex mcp login notion
```

Then finish authorization in your browser.

#### 3. Verify MCP connectivity

Send a simple validation request in Codex, for example:

```text
Please fetch this Notion page: https://www.notion.so/xxxx
```

If the page or database content is returned, MCP is connected.

#### 4. Prepare your diary database (one-time)

If you do not have a diary database yet, ask the agent to create one from the minimal or recommended schema in `skills/notion-ai-diary/references/config-template.md`.  
If you already have one, fetch it first and confirm the data source id and live property names.

#### 5. Enable the skill

Make `skills/notion-ai-diary` available to Codex through your skills path, or reference it directly from this repository.

#### 6. First-run image branch

On first run, the skill asks whether image API credentials are available.

If yes, configure:

```bash
export OPENAI_API_KEY="..."
export OPENAI_BASE_URL="https://api.openai.com/v1"
export OPENAI_IMAGE_MODEL="gpt-image-1"
```

This sets mode to `always_on`, so covers are generated by default for every diary entry.  
If no credentials are available, mode becomes `deferred`, and normal diary runs will not repeatedly prompt for image setup.  
You can use `skills/notion-ai-diary/.env.example` as a template.

#### 7. Write your first entry

Tell the agent:

```text
Use $notion-ai-diary to write today's diary and save it into my Notion diary database.
Fetch schema first, map live fields, update today's page if it exists, otherwise create a new one.
```

#### 8. Check that it landed correctly

Ask the agent to re-fetch the created/updated page and check:

1. title and date
2. key properties
3. body structure
4. cover behavior under the current mode (`always_on` or `deferred`)

#### 9. Use it every day

After setup, a single sentence is enough to run the workflow daily.  
If there is no meaningful interaction that day, the skill uses the playful fallback: `今天摸鱼啦，还没干什么呢～`.

### How the Flow Works

1. Fetch the target Notion database or data source
2. Discover the live schema and map it to diary concepts
3. Search for an entry for the requested date
4. Create or update the page
5. Write the diary body
6. Optionally generate and attach or embed a cover image
7. Re-fetch the saved page when verification matters

### Agent Compatibility

The packaged format in this repository is a Codex skill.

The workflow itself is not Codex-specific:

- Codex can use the skill directly
- Claude or other agents can follow the same workflow by reading the files in `skills/notion-ai-diary`

### Current Boundaries

- Notion file properties often require uploaded file IDs, so external cover images may need to be embedded in the page body instead
- The skill depends on live Notion schema discovery, so databases with unusual property designs may need small mapping adjustments
- This repository may still contain local experimental files outside `skills/notion-ai-diary`; the reusable artifact is the skill folder itself

### What Could Grow Next

- Add a sample `.env.example` for image generation
- Add a minimal demo walkthrough with a sample Notion database
- Split the skill into its own repository if you want a cleaner public package
