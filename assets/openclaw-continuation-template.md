# OpenClaw Continuation Policy

> Put this file in the novel project root when the user wants controlled multi-step continuation.

## Project Root
- Path: `__PROJECT_ROOT__`

## Continuation Unit
- Default: 1 chapter per continuation step
- Optional batch size: `__BATCH_SIZE__`

## Stop Condition
Choose at least one:
- Stop after `__CHAPTER_COUNT__` chapter(s)
- Stop at roadmap milestone: `__MILESTONE__`
- Stop at act boundary: `__ACT_BOUNDARY__`
- Stop when the novel is completed

## Required Read Files Before Each Chapter
- `00-project-overview.md`
- `03-cast-bible.md`
- `05-main-plotlines.md`
- `07-chapter-roadmap.md`
- `08-dynamic-state.md`
- `09-style-guide.md`

## Required Writeback After Each Chapter
- Update `08-dynamic-state.md`
- Append to `logs/writing-log.md`
- If needed, adjust `06-foreshadow-ledger.md`
- If needed, adjust `07-chapter-roadmap.md`

## Escalate Back To User If
- outline pressure becomes contradictory
- a major character arc must be redefined
- the ending direction changes materially
- a chapter cannot be drafted without inventing major unsupported assumptions
- the style guide conflicts with the chapter target

## Safe Marathon Rule
- Never continue indefinitely.
- Never continue without a visible stop condition.
- Never skip file read / chapter control / writeback.
