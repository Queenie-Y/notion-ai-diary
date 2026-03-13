# Prompt Patterns

## Default diary body
Use this when the user has not supplied a stronger format.

```md
![Cover]({COVER_URL})

# Today
I spent today {high-level summary}.

## What I got done
- ...

## Friction or blockers
- ...

## How it felt
...

## Next move
...

## One-line reflection
...
```

Remove the cover line when no image is available.

## No-activity fallback body
Use this when there is no meaningful interaction or work signal for the target date.

```md
# Today
今天摸鱼啦，还没干什么呢～

## What I got done
- 今天先放空和充电，暂时没有实质性产出。

## Friction or blockers
- 暂无明确阻塞，主要是还没启动执行。

## How it felt
节奏慢一点也没关系，先把状态找回来。

## Next move
- 明天先完成一个最小任务，把节奏拉起来。

## One-line reflection
休息也是过程的一部分，明天继续推进。
```

## Writing guidance
- Prefer first person unless the user prefers another voice.
- Keep the body specific enough that the diary is useful later.
- Reflect the actual mood of the day. Do not force positivity.
- End on a concise reflection or next step.

## Encouragement field
If the database has an `encouragement` or similar property:
- write one short line
- make it specific to the day's effort
- avoid repeating the same phrase across entries

Examples:
- `I kept going even when the setup was messy, and that patience mattered.`
- `I turned uncertainty into progress by staying with the problem.`
- `I did not need a perfect plan to make the day count.`

## Cover image prompt skeleton
Use when cover-image mode is `always_on` or when the user explicitly asks for a cover.

```text
Create a warm, story-driven illustration for a daily work diary cover.
Focus keywords from today's summary: {TODAY_KEYWORDS}
Main character: a cute rabbit wearing a lobster shell.
Style: Pixar-style 3D animation look, soft cinematic lighting, clean composition.
Mood: {MOOD}
Scene details: must clearly relate to today's summary keywords and actual work context.
Additional user style request: {OPTIONAL_USER_STYLE}
Composition: clean, readable, suitable as a journal cover image
```

## Cover image guidance
- Default character is fixed: cute rabbit with lobster shell.
- Match the scene to the day rather than forcing the same scene every time.
- Keep the image readable at small sizes.
- Keep the same mascot identity but vary setting and action according to today's keywords.
- If the user provides custom style or character requirements, override the default mascot/style accordingly.
- Avoid embedding text inside the image unless the user explicitly asks for it.
