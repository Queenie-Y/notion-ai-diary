# Notion AI Diary Config Template

Use this file as the reusable mental model for any diary database. Do not treat it as a fixed schema.

## Canonical fields
Map the user's live Notion properties to these canonical fields before writing:

- `title`
- `date`
- `status`
- `priority`
- `time_spent`
- `topics`
- `outputs`
- `blockers`
- `reflection`
- `next_plan`
- `encouragement`
- `cover_image`

## Runtime preferences
Track these runtime preferences for stable behavior:

- `cover_image_mode`
  - `always_on`: generate cover image for every diary entry
  - `deferred`: skip cover by default and revisit setup only when user asks
- `custom_visual_style` (optional)
  - if empty, use the default mascot/style from `prompt-patterns.md`
  - if set, override default visual prompt behavior

## Mapping rules
- Fetch the target data source before writing.
- Use the exact property names returned by Notion MCP.
- Keep the mapping lightweight. A database only needs `title` and `date` to work.
- If a canonical field has no matching property, write that content in the page body instead.
- If the database stores encouragement or praise in a property, avoid duplicating it in the body unless the user wants both.
- If the database has a file property for cover images, do not assume external URLs are accepted. Prefer body embeds unless the user has a supported upload path.
- If `cover_image_mode=always_on`, try cover generation on each run.
- If `cover_image_mode=deferred`, do not ask for image setup during normal diary writing.

## Minimal schema
This is the smallest useful diary database:

- title
- date
- outputs
- reflection
- next_plan

Sample Notion DDL:

```sql
CREATE TABLE (
  "Title" TITLE,
  "Date" DATE,
  "Outputs" RICH_TEXT,
  "Reflection" RICH_TEXT,
  "Next Plan" RICH_TEXT
)
```

## Recommended schema
This schema supports richer diary entries:

- title
- date
- status
- priority
- time_spent
- topics
- outputs
- blockers
- reflection
- next_plan
- encouragement
- cover_image

Sample Notion DDL:

```sql
CREATE TABLE (
  "Title" TITLE,
  "Date" DATE,
  "Status" STATUS,
  "Priority" SELECT('High':red, 'Medium':yellow, 'Low':green),
  "Time Spent" NUMBER,
  "Topics" MULTI_SELECT('Work':blue, 'Learning':green, 'Meetings':orange, 'Ops':gray),
  "Outputs" RICH_TEXT,
  "Blockers" RICH_TEXT,
  "Reflection" RICH_TEXT,
  "Next Plan" RICH_TEXT,
  "Encouragement" RICH_TEXT,
  "Cover Image" FILES
)
```

## Title conventions
Choose the user's preferred pattern when known.

Safe defaults:
- `YYYY-MM-DD Daily Log`
- `YYYY-MM-DD Work Journal`
- `YYYY-MM-DD Reflection`

## Search and update strategy
Before creating a new page:
- search by date
- search by title
- inspect likely matches

If an entry already exists for that date:
- update it instead of creating a duplicate

## Time and timezone
- Use the user's local timezone when turning "today" into an actual date.
- Store exact dates in ISO form when writing Notion date properties.

## No-activity day behavior
If there is no meaningful interaction or work summary for the target date:
- write a playful fallback message (`今天摸鱼啦，还没干什么呢～`)
- avoid fabricated progress
- keep properties lightweight and honest
