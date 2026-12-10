# Changelog

## [1.0.0] - 2026-04-15

### Architecture
* **Scaffold:** Mirrored PromptKit_v2 structure with `toolkit/SKILL.md` as master source.
* **Core Four:** ToolKit is the SSoT for the "Tools" piece (Model, Prompt, Context, **Tools**).
* **Sync Script:** Added `scripts/sync_skills.py` — injects `toolkit/SKILL.md` into all agent config targets.

### Automation
* **GitHub Action:** Added `sync_skills.yml` to enable **Remote Governance**. Pushes to `main` auto-update agent config files.

### Skills
* **DevOps Guide:** Included `toolkit/skills/devops/SKILL_DevOps_Guide.md`.
* **Git Board Governance:** Included `toolkit/skills/governance/SKILL_GitBoard.md`.
* **Profiling Tool:** Included `toolkit/skills/performance/SKILL_Profiling.md`.

### Enforcement
* **Makefile:** Added `check`, `bench`, and `quality_gate` targets.
* **pyproject.toml:** Configured Ruff, MyPy, Radon, and pytest-benchmark.
* **Benchmarks:** Added `benchmarks/test_hotpaths.py` SoA vs OOP baseline.
