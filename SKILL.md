---
name: novel-control-station-openclaw
description: Use when planning, writing, continuing, repairing, revising, or running controlled marathon mode for Chinese long-form fiction inside OpenClaw. Best for multi-chapter novels that need persistent project files, chapter-by-chapter continuity control, dynamic state updates, and OpenClaw-native continuation workflows without PowerShell or codex resume loops.
---

# Novel Control Station for OpenClaw

## Overview

Run Chinese long-form fiction as a controlled OpenClaw project, not a one-shot prompt and not a codex-specific loop. Keep the original method's strengths—document-driven truth files, chapter control, dynamic state updates, continuity protection, and style modules—but adapt the continuation model to OpenClaw-native workflows.

This version is for:
- OpenClaw main session usage
- OpenClaw cron-driven or manually resumed chapter progression
- persistent project folders in the workspace
- safe continuation without PowerShell runners or `codex exec resume`

Do not use this skill for short poems, isolated scenes, or casual prompt-only story snippets.

## Core Design Changes vs upstream

This OpenClaw adaptation intentionally removes:
- PowerShell-based project runner handoff
- `codex exec resume --last`
- endless local loop continuation scripts
- codex-specific recovery instructions

And replaces them with:
- explicit project truth files in the workspace
- one-chapter-at-a-time continuation control
- OpenClaw-friendly logging and state updates
- optional cron/heartbeat orchestration only after the user approves
- resumable drafting through project files, not shell loops

## Hard Rules

- Unless the user explicitly requests another language, all planning files, project control files, and fiction output must be in Chinese. Default to simplified Chinese.
- Do not begin formal novel design until the main plot direction, core character tension, target readership, scale, and ending direction are aligned.
- Do not draft a chapter before reading the required project files.
- Do not treat the writing log as story truth.
- The project truth source is always the standard project file set.
- After every drafted chapter, update the dynamic state before moving on.
- Never use marathon mode as permission to skip outline checks, chapter control, or state updates.
- In OpenClaw, marathon mode means controlled staged continuation, not an unbounded shell loop.
- Default continuation unit is one chapter at a time unless the user explicitly wants a larger batch.
- If the user wants unattended continuation, require a hard stop condition up front (for example: stop after 1 chapter / 3 chapters / roadmap milestone / explicit completion flag).
- If assumptions are made during drafting, record them in `08-dynamic-state.md`.

## Standard Project Files

Maintain these files in every novel project:

- `00-project-overview.md`
- `01-theme-and-proposition.md`
- `02-worldbuilding.md`
- `03-cast-bible.md`
- `04-relationship-map.md`
- `05-main-plotlines.md`
- `06-foreshadow-ledger.md`
- `07-chapter-roadmap.md`
- `08-dynamic-state.md`
- `09-style-guide.md`
- `logs/writing-log.md`

When creating them, read `references/document-templates.md`.

## OpenClaw-native Marathon Model

The safe continuation model is:

1. Read project truth files.
2. Determine the next chapter target from `07-chapter-roadmap.md` and `08-dynamic-state.md`.
3. Generate a chapter control card.
4. Draft the next chapter.
5. Run quality / continuity / writeback checks.
6. Update `08-dynamic-state.md` and `logs/writing-log.md`.
7. Stop.
8. Only continue automatically if the user explicitly asked for multi-step continuation and a stop condition exists.

This means marathon mode in OpenClaw should be implemented as repeated controlled turns, not as an infinite local script.

## Startup / Bootstrap Workflow

When starting a new novel project:

1. If the user only gives a few sentences, still proceed. Extract the minimum viable project definition first, instead of forcing a long interview.
2. Read `references/quick-start-openclaw.md`.
3. Align genre, audience, protagonist, core tension, intended length, and ending direction.
4. Initialize the project folder with `scripts/init_novel_project.py`.
5. Read `references/interview-and-handoff-flow.md`.
6. Read `references/document-templates.md`.
7. Build the initial outline and cast dossier before drafting chapter 1.
8. If the user wants future unattended continuation, create a lightweight project note that defines:
   - continuation unit
   - stop condition
   - acceptable autonomy level
   - when to escalate back to the user

Use `assets/openclaw-continuation-template.md` for that handoff note.

The goal is that a user can provide only a compact brief and still get a proper long-form project scaffold.

### Minimal OpenClaw bootstrap input

A user can start with only a short brief such as:
- 题材
- 主角是谁
- 核心冲突
- 风格倾向
- 长度倾向
- 结局方向

If details are missing, make explicit assumptions and record them in `08-dynamic-state.md` instead of blocking progress.

### Bootstrap script

Use:

```bash
python3 scripts/init_novel_project.py <project_root> "<用户的简短开书需求>"
```

This creates the standard file set plus an OpenClaw continuation policy note.

If the script succeeds, the next step is always:
- fill the control files
- produce the outline and cast dossier
- only then draft chapter 1

Do not jump straight from a one-paragraph brief into final chapter drafting.

## Writeback helper

After drafting a chapter, you may use:

```bash
python3 scripts/writeback_stub.py <project_root> <chapter_label> <chapter_summary> <next_pressure>
```

This does not replace human judgment, but helps enforce disciplined state updates in OpenClaw workflows.

## One-step continuation helper

Before continuing a project, you may use:

```bash
python3 scripts/continue_novel_once.py <project_root>
```

Use this to validate that the required truth files exist before drafting the next chapter.

Then generate the next chapter brief with:

```bash
python3 scripts/generate_next_chapter_brief.py <project_root>
```

This produces an OpenClaw-friendly structured brief for the next chapter so the agent does not have to improvise the continuation state from scratch.

Recommended continuation order:
1. `continue_novel_once.py`
2. `generate_next_chapter_brief.py`
3. read project truth files
4. produce chapter control card
5. draft one chapter
6. `writeback_stub.py` or manual disciplined writeback

Do not treat these helpers as an autonomous infinite runner.

## Core files to keep in sync for real long-form success

If the goal is a readable complete novel rather than a few decent chapters, the minimum critical files are:
- `03-cast-bible.md`
- `05-main-plotlines.md`
- `07-chapter-roadmap.md`
- `08-dynamic-state.md`

If these drift or go stale, the project will degrade even if individual chapter prose still looks fluent.

The skill should prioritize keeping these files alive over writing flashy but continuity-breaking chapters.

## Chapter Drafting Workflow

Before each chapter:
- read `00-project-overview.md`
- read `03-cast-bible.md`
- read `05-main-plotlines.md`
- read `07-chapter-roadmap.md`
- read `08-dynamic-state.md`
- read `09-style-guide.md`
- read `references/chapter-control-card.md`

Then:
- define what this chapter must change
- define which line(s) advance
- define which debt / foreshadow / relationship pressure must re-enter
- draft the chapter
- read `references/quality-and-writeback-checks.md`
- update `08-dynamic-state.md`
- append to `logs/writing-log.md`

## Continuity / Marathon Safety

Before continuing beyond a single chapter, always confirm:
- whether the user wants one chapter or a batch
- the stop condition
- whether silence means continue or stop

If the user says “keep going”, still anchor the run with a bounded target such as:
- next 1 chapter
- next 3 chapters
- until roadmap milestone X
- until act boundary

Do not create an infinite continuation loop.

For continuity-specific checks, read:
- `references/continuity-and-marathon-mode.md`
- `references/logging-rules.md`

## Optional OpenClaw Automation

If the user explicitly wants automation, OpenClaw-native options are:

### Option A: Manual staged continuation
Stay in the main session and continue chapter by chapter.

### Option B: Bounded cron continuation
Create an OpenClaw cron job only after explicit approval. The cron job should:
- run a bounded continuation step
- write back project state
- stop at a declared checkpoint
- never run unbounded forever

### Option C: Spawned session continuation
Use an OpenClaw ACP or sub-session only when the user asks for isolated sustained drafting.

## What this skill should never do

- Never create or suggest PowerShell loops for unattended endless continuation.
- Never rely on `codex exec resume` or codex-specific state restoration.
- Never replace project truth files with a graph-only memory layer.
- Never keep drafting after the chapter batch limit has been reached.
- Never hide assumptions or state transitions from the project files.

## Files to Read on Demand

Read these only when relevant:

- `references/document-templates.md` — when creating or restoring project truth files
- `references/chapter-control-card.md` — before chapter drafting
- `references/quality-and-writeback-checks.md` — after drafting and before writeback
- `references/continuity-and-marathon-mode.md` — when continuity pressure is rising or the project enters multi-chapter continuation
- `references/logging-rules.md` — when updating logs
- `references/interview-and-handoff-flow.md` — during startup alignment

## Asset

- `assets/openclaw-continuation-template.md` — project-level continuation policy note for OpenClaw-native staged marathon usage

## Recommended output style

When working with the user, keep outputs structured:
- 当前阶段
- 已读文件
- 本章目标
- 风险点
- 下一步

For unattended or semi-attended continuation, always report:
- completed chapter(s)
- updated files
- unresolved risks
- next recommended checkpoint
