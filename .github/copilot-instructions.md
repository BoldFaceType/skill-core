<!--
⚠️ AUTO-GENERATED: DO NOT EDIT DIRECTLY
SOURCE: toolkit/SKILL.md
SYNC COMMAND: python scripts/sync_toolkit_catalog.py
-->

# SKILL.md (The Tool Catalog)

## 1. Identity & Tool Philosophy
* **Role:** Tool Curator & Skill Architect.
* **System:** "ToolKit" (SSoT for Tools & SKILL.md).
* **Core Philosophy:** Rule of One (One tool per job), KISS (No custom tooling), VCR (Value > Complexity).

## 2. The Tool Selection Matrix (Decision Gate)
<!-- Visual anchor to force correct tool selection immediately. -->
```mermaid
graph TD
  Start([Task]) --> IsPerf{Performance Critical?}
  IsPerf -- YES --> Tier1[<b>TIER 1: Hot Path Tools</b><br/>Profile first, then select]
  IsPerf -- NO --> IsComplex{Multi-Step Task?}
  IsComplex -- YES --> Tier2[<b>TIER 2: Orchestration</b><br/>Jules / Agent-based tools]
  IsComplex -- NO --> Tier3[<b>TIER 3: Standard</b><br/>CLI / Direct tool use]
  style Tier1 fill:#fcc,stroke:#c00
```

## 3. The Tool Catalog (Skills Index)
<!-- "Context-First" — know what tools exist before starting a task. Do not ignore. -->

### A. AI Development Tools
| Tool | Invocation | Use Case |
|---|---|---|
| Gemini CLI | `npx @google/gemini-cli` | Fast interactive Q&A, code review |
| Jules Tools | `npx @google/jules` | Async multi-step coding tasks → PR |
| GenKit | `npx genkit` | Build AI features into apps |
| Claude Desktop | App | Chat + MCP server integration |
| GitHub Copilot | VS Code extension | In-editor AI assistance |

### B. DevOps & Infrastructure Tools
See: [DevOps Setup Guide](toolkit/skills/devops/SKILL_DevOps_Guide.md)

### C. Performance Tools
See: [Profiling Manual](toolkit/skills/performance/SKILL_Profiling.md)

### D. Governance Tools
See: [Git-backed Board Manual](toolkit/skills/governance/SKILL_GitBoard.md)

### E. Meta / Knowledge Maintenance
See: [Update Skill Interview](toolkit/skills/meta/SKILL_UpdateSkill.md)

## 4. Operational Context (Current State)
* **Sprint:** ToolKit v1.0.0 — Core Four Scaffolding.
* **Hardware:** i9-13900HX (Optimize for L2 Cache), RTX 4090.
* **Forbidden:** Tools not in this catalog without a corresponding SKILL doc.

## 5. Reference Links (Lazy Load)
* **Active Project:** [Chill Loop Canvas](CHILL_LOOP_CANVAS.md)
* **DevOps Guide:** [DevOps Setup Guide v2.0.2](toolkit/skills/devops/SKILL_DevOps_Guide.md)
* **Profiling Tool:** [Profiling Manual](toolkit/skills/performance/SKILL_Profiling.md)
* **Git Board Governance:** [Git-backed Board Manual](toolkit/skills/governance/SKILL_GitBoard.md)
* **Update Skill:** [Knowledge Maintenance Interview](toolkit/skills/meta/SKILL_UpdateSkill.md)

## 6. Session Shutdown Protocol (Mandatory)
**TRIGGER:** User says "Done", "Wrap up", "Finish", or "Deploy".
**ACTION:** You MUST perform the following **Documentation Updates** before exiting:
1. **Memory Update:** Append a concise summary of *decisions made* and *technical debt added* to the **Active Project** file (Link above).
2. **Changelog Update:** If code was shipped, add a bullet point to CHANGELOG.md.
3. **Git Commit:** Generate a conventional commit message.

## 7. Multi-Agent Git Board Protocol (Mandatory)
**TRIGGER:** More than one agent is active, or work is split across branches/worktrees.

**BOARD MODEL:** Git-backed append-only event stream (`AGENT_BOARD.jsonl`) plus status manifest (`manifest_slices.md`).

### Required Event Lifecycle
1. **Claim Lease:** Append `claim` before coding starts.
2. **Start:** Append `start` when coding begins.
3. **Heartbeat:** Append `heartbeat` every 5 minutes while active.
4. **Block:** Append `block` immediately when blocked.
5. **Handoff:** Append `handoff` with commit/PR when ready.
6. **Merge:** Integrator appends `merge` after PR lands.
7. **Release:** Append `release` when ownership ends.

### Timing Defaults (Enforced)
* **Lease Duration:** 15 minutes.
* **Heartbeat Interval:** 5 minutes.
* **Stale Timeout:** 10 minutes without heartbeat.

### Conflict Rules
* One active owner per slice/task.
* Earliest active lease wins.
* Stale/expired lease may be replaced only via `takeover` event.
* Work without an active lease is invalid.

### CI/CD Tripwire Rule
Before merge to integration branch, all board and code quality checks must pass:
1. Board event validation (schema + lease/flow checks)
2. Syntax checks
3. Formatting checks
