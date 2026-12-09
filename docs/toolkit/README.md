# ToolKit v1.0.0 (Tool Catalog Edition)

**Role:** Core Four — Tools Pillar
**Philosophy:** Rule of One | KISS | VCR
**Architecture:** SSoT for Tools & SKILL.md | Remote Governance via GitHub Actions

## The Core Four
ToolKit is the "Tools" piece of the Core Four system:
* **Model:** Architecture — how code is structured.
* **Prompt:** `PromptKit_v2` — the Constitution (`AGENTS.md`), how agents think.
* **Context:** Memory — persistent knowledge across sessions.
* **Tools:** `ToolKit` — this repo, the Tool Catalog (`SKILL.md`), what tools exist and how to use them.

## Quick Start

```bash
# 1. Install Dependencies
pip install -e .[dev]

# 2. Deploy Tool Catalog (Inject SKILL.md content into Tools)
python scripts/sync_toolkit_catalog.py

# 3. Validate Quality (Lint + Complexity)
make check

# 4. Validate Performance (Tripwire)
make bench
```

## How-To Instructions

### Adding or Modifying the Tool Catalog
You modify the "Master Tool Catalog" at **`toolkit/SKILL.md`**.
*   **To Edit:** Open `toolkit/SKILL.md` and update the tool index or operational context.
*   **To Add Skills:** Create a new Markdown file in `toolkit/skills/` and add a "Lazy Load" link to it in the `Reference Links` section of `toolkit/SKILL.md`.

### Manual Syncing
If you are working locally and want to push your Tool Catalog changes to your local AI tools immediately:
```bash
python scripts/sync_toolkit_catalog.py
```

### Remote Governance (GitHub SSoT)
1. Edit `toolkit/SKILL.md` on GitHub or push a local change.
2. The **GitHub Action** will automatically run the sync script and commit the updated `.gemini/GEMINI.md`, `CLAUDE.md`, `SKILL.md`, `.codex/config.toml`, `.prompts/instructions.md`, and `.github/copilot-instructions.md` files.
3. Perform a `git pull` locally to update your local agent's "toolkit."

## FAQ

### What is ToolKit?
ToolKit is the "Tools" SSoT in the Core Four system. It manages `SKILL.md` — the Tool Catalog — as a deployment artifact, ensuring all AI agents have a consistent, up-to-date view of available tools and skills.

### How does it work?
The `sync_toolkit_catalog.py` script **injects** the content of `toolkit/SKILL.md` directly into the config files of your AI tools (Gemini, Claude, Codex, Theia, Copilot), ensuring they always know what tools are available.

### How is it different from PromptKit_v2?
* **PromptKit_v2** manages `AGENTS.md` — the "Constitution" (how to think, architecture rules).
* **ToolKit** manages `SKILL.md` — the "Tool Catalog" (what tools exist, how to use them).
Both are complementary SSoTs in the Core Four system.

### How do we coordinate parallel agents safely?
Use the Git-backed board protocol.
* **Board:** `AGENT_BOARD.jsonl` (append-only events)
* **Manifest:** `manifest_slices.md` (human-readable snapshot)
* **Protocol:** Claim → Start → Heartbeat → Handoff → Merge → Release
* **Timing:** 15m lease, 5m heartbeat, 10m stale timeout

Reference: `toolkit/skills/governance/SKILL_GitBoard.md`

## The "Rule of One" Principle
Every tool has one job. No redundant tools without removing another.
*   **Adding a tool:** Requires a `SKILL_<Name>.md` doc in `toolkit/skills/`.
*   **Removing a tool:** Update `toolkit/SKILL.md` and delete the SKILL doc.
