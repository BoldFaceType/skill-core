# SKILL: Update Skill (Knowledge Maintenance Interview)

**Trigger:** A SKILL doc is stale, a tool has changed versions, a workflow has been updated, or you discover a gap (missing gotcha, broken link, deprecated command).
**Context:** Run this interview *before* editing any SKILL doc. It prevents partial updates and ensures the diff is intentional and complete.

---

## 0. Pre-Flight — Identify the Target

> Answer these before opening the SKILL doc.

| # | Question | Your Answer |
|---|---|---|
| 0.1 | What is the **name** of the SKILL doc being updated? | |
| 0.2 | What is its **current version / last-updated date**? | |
| 0.3 | What **triggered** this update? (tool update · broken step · new gotcha · periodic review) | |
| 0.4 | Who is the **subject-matter expert** for this change? (you · teammate · release notes) | |

---

## 1. Inventory — What Does the Current Skill Cover?

> Read the existing SKILL doc top-to-bottom. For each section, rate it: ✅ Still accurate · ⚠️ Needs work · ❌ Remove.

| Section | Status | Notes |
|---|---|---|
| Identity / Trigger / Context block | | |
| Step-by-step procedures | | |
| Command Reference / code blocks | | |
| Expected outputs / verification steps | | |
| Gotchas & Workarounds | | |
| Links (docs, repos, tickets) | | |
| CI / Tripwire rules | | |
| Version / date stamp | | |

---

## 2. Delta — What Changed?

> One question per change category. Skip any that don't apply.

### 2A. Tool / Dependency Changes
- What is the **new version** of the primary tool? (old → new)
- Did the **installation command** change? (yes/no — if yes, new command?)
- Did any **flags, subcommands, or config keys** change or get deprecated?
- Are there new **required prerequisites** not previously documented?

### 2B. Workflow / Process Changes
- Which **steps** are now in a different order?
- Which steps are now **no longer required**?
- Are there **new mandatory steps** that must be added?
- Did any **expected output** change (different log format, new prompt, renamed file)?

### 2C. Environment Changes
- Has the **target OS / runtime / shell** changed?
- Are there new **environment variables** or config files involved?
- Did any **path, port, or URL** change?

---

## 3. Additions — What Must Be Added?

> Be specific. Each addition becomes a concrete edit.

| # | Question | Your Answer |
|---|---|---|
| 3.1 | What **new commands or scripts** need to be documented? | |
| 3.2 | Are there **new tools** that belong in the Tool Catalog table? | |
| 3.3 | What **new gotchas or known issues** did you encounter? | |
| 3.4 | Are there **new workarounds** for existing gotchas? | |
| 3.5 | What **new links** (release notes, issue trackers, docs pages) are relevant? | |
| 3.6 | Should a **new section** be added to the doc (e.g., Troubleshooting, Migration)? | |

---

## 4. Deletions — What Must Be Removed?

| # | Question | Your Answer |
|---|---|---|
| 4.1 | Which commands or steps are **deprecated / no longer work**? | |
| 4.2 | Which tools or flags have been **removed upstream**? | |
| 4.3 | Which links are **dead or redirected**? | |
| 4.4 | Which gotchas are **no longer relevant** (bug fixed, version no longer supported)? | |
| 4.5 | Is there any content that is **duplicated** in another SKILL doc and should be replaced with a link? | |

---

## 5. Quality Gate — SKILL Convention Check

> Verify the updated doc still follows SKILL best practices before committing.

- [ ] **Trigger line** is present and specific (not "when needed").
- [ ] **Sections are numbered** and match the SKILL template structure.
- [ ] Every **code block** is fenced with the correct language tag (`bash`, `powershell`, `json`, etc.).
- [ ] Every **external link** has been opened and confirmed live.
- [ ] **Expected outputs** are shown for every non-trivial command.
- [ ] **Gotchas** section exists (even if empty, note "None known at this version").
- [ ] **Version / last-updated date** is updated to today.
- [ ] The lazy-load link in `toolkit/SKILL.md` **Section 5** points to the correct path.
- [ ] `python scripts/sync_toolkit_catalog.py` was re-run after saving.

---

## 6. Output — Produce the Updated SKILL Doc

After completing Phases 0–5, apply your answers as a diff to the target SKILL doc:

```bash
# 1. Edit the target SKILL doc
$EDITOR toolkit/skills/<category>/SKILL_<Name>.md

# 2. Re-sync all agent config targets
python scripts/sync_toolkit_catalog.py

# 3. Commit with a conventional message
git add toolkit/skills/<category>/SKILL_<Name>.md SKILL.md CLAUDE.md .gemini/GEMINI.md \
        .codex/config.toml .prompts/instructions.md .github/copilot-instructions.md
git commit -m "docs(skill): update SKILL_<Name> — <one-line summary of what changed>"

# 4. Run the Session Shutdown Protocol (update CHILL_LOOP_CANVAS.md + CHANGELOG.md)
```

---

## 7. Gotchas

* **Don't edit synced files directly.** `CLAUDE.md`, `.gemini/GEMINI.md`, etc. are overwritten by `sync_toolkit_catalog.py`. Edit `toolkit/SKILL.md` or the target SKILL doc only.
* **Partial updates are worse than no update.** If you can't answer all questions in a phase, mark it `⚠️ TODO` in the doc and open a tracking issue rather than committing a half-finished edit.
* **Link rot is silent.** Always open links in a browser — a 301 redirect counts as broken for documentation purposes.
* **Version stamps matter.** An undated doc is indistinguishable from an outdated one. Always add `**Last Updated:** YYYY-MM-DD` at the top.
