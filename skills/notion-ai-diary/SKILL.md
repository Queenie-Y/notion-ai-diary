---
name: notion-ai-diary
description: Create or update AI-assisted daily diary entries in a Notion database. Use when Codex needs to turn conversation notes, work logs, or a user's recap into a structured Notion journal entry, optionally generate a cover image, and populate configurable database properties.
---

# Notion AI Diary

## Overview
Use this skill to write daily diary or work log entries into Notion without assuming a fixed database schema, writing voice, or image style.

Read `references/config-template.md` before writing. Read `references/prompt-patterns.md` when the user wants a page template, a journal tone, or a generated cover image.
This skill assumes Notion MCP access is available. The workflow is portable to other agents, but this package is formatted as a Codex skill.

## Workflow

### 1) First-run onboarding for cover image
Handle first use before writing any diary entry.

Ask once:
- Does the user already have an image generation API key available?

Branch behavior:
- If yes:
  - guide the user to set `OPENAI_API_KEY`
  - optionally set `OPENAI_BASE_URL` and `OPENAI_IMAGE_MODEL`
  - set cover-image mode to `always_on`
  - default to generating a cover image on every diary run
- If no:
  - set cover-image mode to `deferred`
  - skip cover generation silently during normal diary runs
  - only revisit image setup when the user explicitly mentions this skill, asks about covers, or asks to enable image generation

Never repeatedly prompt for image setup during regular diary writing when mode is `deferred`.

### 2) Discover the Notion target
Fetch the target page, database, or data source first.

Determine:
- Which data source should receive diary entries
- Whether a page for the target date already exists
- Whether the database uses a reusable template page
- The exact property names and value options from the live schema

Never assume property names from this skill. Always use the fetched schema exactly as returned by Notion.

If the user does not have a diary database yet, create one using the minimal or recommended schema from `references/config-template.md`, then continue with the rest of the workflow.

### 3) Map the schema
Map the live Notion schema to the canonical diary fields in `references/config-template.md`.

Minimum required fields:
- `title`
- `date`

Recommended fields:
- `status`
- `priority`
- `time_spent`
- `outputs`
- `blockers`
- `reflection`
- `next_plan`
- `topics`
- `encouragement`
- `cover_image`

If the target database does not have some recommended fields, keep the entry useful with the fields that exist and place the rest in the page body.

### 4) Gather diary inputs
Collect the minimum information needed to write a credible entry.

Infer from the current conversation whenever possible:
- target date
- completed work
- blockers or risks
- emotional tone or reflection
- next steps
- time spent
- priority
- topics or tags

Ask only for missing details that materially change the diary entry.

If there is no meaningful interaction or work signal for the target date, use the no-activity fallback:
- Body should explicitly and playfully note: `今天摸鱼啦，还没干什么呢～`
- Keep the entry lightweight rather than inventing fake progress
- Suggested property fallback:
  - outputs: no substantial output yet
  - blockers: none or not started
  - reflection: playful low-activity summary
  - next_plan: one concrete action to restart momentum tomorrow

### 5) Write the page body
Write in the user's preferred voice. Default to first person if no preference was given.

Use the body pattern from `references/prompt-patterns.md` unless the user already has a stronger house style or template.

Rules:
- Keep the body reflective and concrete
- Align with the user's existing diary voice when examples exist
- Do not duplicate content across both body and properties unless the database or page template expects it
- If the database has a template page, keep the body compatible with that template

### 6) Generate a cover image
Generate a cover image when either condition is true:
- cover-image mode is `always_on`
- the user explicitly asks for a cover

If image API credentials are available, use `scripts/generate_cover_image.py`.

Default style when the user did not override it:
- Pixar-style cute rabbit wearing a lobster shell
- scene composition linked to today's summary keywords
- warm, readable, story-driven diary-cover composition

If the user provides a custom visual style or character, user preference overrides the default.

### 7) Make the image usable in Notion
Notion file properties commonly require uploaded file IDs rather than arbitrary external URLs.

Preferred order:
1. Use the user's existing Notion upload flow if one exists
2. If no upload flow exists, host the image at a public URL and embed it at the top of the page body
3. Leave a file property empty rather than writing a broken external URL into it

### 8) Create or update the entry
Search for an existing entry by date or title before creating a new page.

When updating:
- preserve user-authored sections unless the task is to fully rewrite the page

When creating:
- use the user's preferred title pattern
- otherwise default to `YYYY-MM-DD Daily Log`

Set the mapped properties that exist in the target schema, then write the page body. If a cover image exists, place it at the top of the body.

### 9) Verify the result
Re-fetch the saved page when the operation is important, involved multiple updates, or used a custom template.

Check:
- title
- date
- key properties
- body structure
- cover image placement

## Resources
- `references/config-template.md`
- `references/prompt-patterns.md`
- `scripts/generate_cover_image.py`
