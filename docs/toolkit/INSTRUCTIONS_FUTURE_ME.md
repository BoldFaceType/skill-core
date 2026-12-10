# Handoff: ToolKit v1.0.0

**To:** Jeremie (Future)
**From:** Jeremie (Past)
**Date:** 2026-04-15

## The Core Four (Why this repo exists)
ToolKit is the "Tools" pillar of the Core Four system:
* **Model:** Architecture — how code is structured.
* **Prompt:** `PromptKit_v2` — the Constitution (`AGENTS.md`), how agents think.
* **Context:** Memory — persistent knowledge across sessions.
* **Tools:** `ToolKit` — this repo, the Tool Catalog (`SKILL.md`), what tools exist.

## Critical Workflows

1. **New Project Init:**
   * Clone this repo.
   * Run `python scripts/sync_toolkit_catalog.py`.
   * This **Injects** the tool catalog into Gemini/Claude/Codex/Copilot config files.

2. **Adding a New Skill:**
   * Create a `SKILL_<Name>.md` file in `toolkit/skills/<category>/`.
   * Add a "Lazy Load" link to it in Section 5 of `toolkit/SKILL.md`.
   * Run `python scripts/sync_toolkit_catalog.py` (or push to `main` for auto-sync).

3. **The Tripwire:**
   * Run `make quality_gate` before every push.
   * If `make bench` fails, you used an Object in a Hot Path. Fix it.

4. **Governance:**
   * Edit `toolkit/SKILL.md` to change the tool catalog.
   * Do NOT edit `CLAUDE.md`, `.gemini/GEMINI.md`, etc. directly — they will be overwritten by the sync script.

## Operational Constraints
* **Rule of One:** One tool per job. No redundant tools without removing another.
* **Vetting:** Every new skill requires a `SKILL_<Name>.md` doc before it can be referenced.

**Status:** RepoReady.
**Action:** Deploy.
