# ADR-0006: Consolidate ToolKit and skill-workflow into Skill Core

- **Status:** ACCEPTED
- **Date:** 2026-12-09

## Context

Three repos overlapped: `ToolKit` (private, first-party skills, tools, agent-config sync), `skill-workflow` (empty), and `skill-core` (locked, vendored third-party skills, workflows, CI). Skill Core is the most complete and most recently active.

## Decision

- `skill-core` is the single repo; name and public visibility are unchanged. ToolKit content is published with it.
- ToolKit lives under `toolkit/` so its internal links stay valid: catalog `toolkit/SKILL.md`, first-party skills `toolkit/skills/`, `toolkit/benchmarks/`, `toolkit/infra/`. Its docs are in `docs/toolkit/`.
- First-party skills are not vendored or upstream-locked. `skill-core/own.json` records a sha256 per file; `scripts/lock_own.py --check` runs in CI.
- `sync_skills.py` became `scripts/sync_toolkit_catalog.py`. It still injects the catalog into agent config files. It is separate from `project_skills.py`, which projects locked third-party skills.
- `skill-workflow` held nothing and is deleted. `ToolKit` is archived with a pointer here.

## Not done

First-party skills are not yet projected into `.agents/skills/`. They use `SKILL_*.md` names rather than the `<name>/SKILL.md` layout that projection expects.
