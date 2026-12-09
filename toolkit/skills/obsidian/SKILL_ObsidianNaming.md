# SKILL: Obsidian-Claude Vault — Naming & Taxonomy

> **Canonical location (SSoT):**
> `C:\Dev\projects\ToolKit\skills\obsidian\SKILL_ObsidianNaming.md`
> GitHub: `https://github.com/BoldFaceType/ToolKit/blob/main/skills/obsidian/SKILL_ObsidianNaming.md`
>
> **Mirror (vault-local copy):**
> `C:\Dev\projects\Obsidian-Claude\obsidian-claude-setup\docs\SKILL_ObsidianNaming.md`
>
> When doing any Obsidian-Claude vault work, load this file first.
> It defines the authoritative naming conventions, tag taxonomy, frontmatter schema,
> and note-type rules for the vault at `C:\Dev\projects\Obsidian-Claude`.

---

## Overview: Two Note Types, Two Conventions

| Note Type | Filename Convention | `note_type` value |
|---|---|---|
| **Thread** | `YYYY-MM-DD-<slug>-<uuid8>-pt##.md` | `thread` |
| **Atomic** | `[Intent]_[Subject]_[Context].md` | `atomic` |
| **MOC** | `MOC_[Topic].md` | `moc` |

Atomic note filenames encode intent directly. Thread exports keep UUID slugs — Action labels
are ambiguous on conversational threads and are captured instead in the `intents:` frontmatter field.

---

## 1 · Three-Tier Tag Taxonomy

All three tiers required on atomic notes. Threads require Tier 1 + Tier 2 minimum.

### Tier 1 — `provider/` · Who generated this content

| Tag | Source |
|---|---|
| `provider/anthropic` | Claude (any version) |
| `provider/openai` | ChatGPT / GPT-4o etc. |
| `provider/google` | Gemini |

---

### Tier 2 — `domain/` · Semantic subject area (exactly one per note)

| Tag | What belongs here | Explicitly excludes |
|---|---|---|
| `domain/ml-foundations` | Core ML/DL theory, neural nets, training, quantization, FPGAs, model merging, LoRA/PEFT | Prompting, RAG, local deployment |
| `domain/llm-engineering` | Prompting, fine-tuning, reasoning, context mgmt, model behavior | Core theory |
| `domain/rag-systems` | RAG pipelines, vector DBs, embeddings for retrieval, knowledge graphs for QA | General embedding theory |
| `domain/local-ai` | Ollama, Open-WebUI, LM Studio, local inference stack | Agents, general Docker/infra |
| `domain/agentops` | Agents, MCP servers, multi-agent orchestration, agentic tooling | Local model setup |
| `domain/software-dev` | General programming, Python, algorithms, IDEs, databases, tooling | AI-specific content |
| `domain/pkm` | Obsidian, knowledge management, this vault | |
| `domain/clinical-ai` | Medical AI, nursing informatics, clinical NLP | |
| `domain/hybridloop` | Cross-domain projects, investment/portfolio strategy | |
| `domain/chillloop` | IoT, smart home, ESP32, MQTT, Android/mobile | |
| `domain/general` | Personal, off-topic, miscellaneous — escape hatch, not a real domain | |

**Ambiguous pairs** — use note body (not just title) to resolve:

| Pair | Signal to look for |
|---|---|
| `ml-foundations` ↔ `llm-engineering` | Core theory vs. applied prompting |
| `agentops` ↔ `local-ai` | Using Ollama as agent runtime vs. local inference endpoint |
| `rag-systems` ↔ `ml-foundations` | Retrieval use vs. embedding theory |

---

### Tier 3 — `concept/` · Atomic topics (one or more per note, pipeline-generated)

Naming rules: `concept/kebab-case`, no generic noise words (`ai`, `llm`, `dev`, `python`).

Example registry (non-exhaustive):

```
concept/rag              concept/embeddings        concept/fine-tuning
concept/lora             concept/peft              concept/mcp
concept/prompt-engineering                         concept/agents
concept/docker           concept/mqtt              concept/home-assistant
concept/knowledge-graph  concept/pkm               concept/obsidian
concept/clinical-nlp     concept/model-merging     concept/vector-db
concept/graph-db         concept/quantization      concept/ollama
concept/open-webui       concept/duckdb            concept/dataview
```

New concepts proposed by the classifier go to review gate before registry entry.

---

## 2 · Intent Vocabulary (closed — 7 values)

Used in two places:
- **Thread frontmatter** → `intents:` field (0–3 values, classifier-assigned, confidence ≥ 0.7)
- **Atomic filenames** → the `[Intent]` component of `[Intent]_[Subject]_[Context].md`

| Intent | Use when the note… |
|---|---|
| `setup` | Covers installation, configuration, or getting started |
| `debug` | Covers debugging, diagnosing, or fixing a problem |
| `compare` | Evaluates tradeoffs, benchmarks, or alternatives |
| `decide` | Narrows options to a recommendation or decision |
| `reference` | Is a lookup table, checklist, or quick-reference |
| `synthesize` | Distills, summarizes, or connects multiple sources |
| `explore` | Surveys a concept, answers what-is, gives an overview |

**Rules:**
- Threads: cap at 3 intents; if 4+ would apply, the thread wanders → leave `intents:` empty
- Atomics: exactly **one** intent per filename (the note's primary purpose)
- Confidence threshold for classifier: ≥ 0.7; below that, omit `intents:` entirely

---

## 3 · Atomic Note Naming: `[Intent]_[Subject]_[Context].md`

Applies **only to atomic notes** — hand-crafted distillations from threads.

### Components

| Component | Rules | Examples |
|---|---|---|
| **Intent** | One value from the closed vocab above | `setup`, `debug`, `compare` |
| **Subject** | Primary topic, kebab-case; map to existing `concept/` tag where possible | `ollama`, `rag-pipeline`, `lora-finetuning` |
| **Context** | Qualifier that disambiguates from other notes on the same subject | `wsl`, `production`, `8b-model`, `supabase` |

### Examples

```
setup_ollama_wsl.md
debug_rag_production.md
compare_lora-methods_8b-model.md
decide_vector-db_local-stack.md
reference_ollama-models_local.md
synthesize_peft-approaches_efficiency.md
explore_knowledge-graphs_clinical-ai.md
```

---

## 4 · Frontmatter Schema v0.1.0

### Thread notes

```yaml
---
title: "Exact conversation title"
date: YYYY-MM-DD
updated: YYYY-MM-DD
provider: anthropic          # replaces old source: claude-export
model: claude-3-5-sonnet     # model used, if known
note_type: thread
domain: ml-foundations       # Pass 1 classifier output — single value
intents:                     # Pass 2 classifier output — 0-3 values, omit if low confidence
  - setup
  - debug
thread_id: c725e458          # renamed from uuid
part: 1
total_parts: 3
tags:
  - provider/anthropic
  - domain/ml-foundations
  - concept/lora
  - concept/peft
---
```

### Atomic notes

```yaml
---
title: "Human-readable title"
date: YYYY-MM-DD
updated: YYYY-MM-DD
note_type: atomic
domain: ml-foundations
related:
  - "[[setup_ollama_wsl]]"
  - "[[explore_lora_overview]]"
tags:
  - domain/ml-foundations
  - concept/lora
  - concept/peft
---
```

### MOC notes

```yaml
---
title: "ML Foundations MOC"
date: YYYY-MM-DD
updated: YYYY-MM-DD
note_type: moc
domain: ml-foundations
tags:
  - domain/ml-foundations
---
```

### Retired / replaced fields

| Old field | Replacement | Notes |
|---|---|---|
| `source: claude-export` | `provider: anthropic` | |
| `uuid` | `thread_id` | Same value, label corrected |
| `topic` | `domain` | Semantic domain, not folder name |
| Noise tags (`rag`, `ai`, `python`, `dev`, `llm`) | `concept/` or `domain/` prefixed | Bare noise tags retired |

---

## 5 · Folder Structure

```
vault/
├── anthropic/
│   ├── threads/          # Thread exports from Claude
│   └── atomic-notes/     # Hand-crafted atomic notes (Intent_Subject_Context.md)
├── openai/
│   ├── threads/
│   └── atomic-notes/
├── google/
│   ├── threads/
│   └── atomic-notes/
├── MOCs/                 # Map-of-content notes (MOC_Topic.md)
└── _meta/                # Vault config, templates, dashboards
```

---

## 6 · Classification Pipeline (3-Pass)

See `PKB_Classification_Plan.md` in the Obsidian-Claude repo for full pipeline spec.

| Pass | Input | Output | Confidence threshold |
|---|---|---|---|
| **Pass 1** — Domain | Note body (~4k tokens) | `domain:` (one of 10 + general) | ≥ 0.6; else → `general` |
| **Pass 1b** — Disambiguation | Note body | Resolves ambiguous pairs | Triggered when P1 confidence 0.4–0.7 in an overlap zone |
| **Pass 2** — Intent | Conditioned on domain | `intents:` (0–3 values) | ≥ 0.7; else omit field |
| **Pass 3** — Concept | Conditioned on domain | `concept/` tags (2–7 per note) | ≥ 0.5; new concepts → review gate |

---

## 7 · Quick Reference: Checklist

When creating or retrofitting any note:

- [ ] `note_type` frontmatter field set (`thread` / `atomic` / `moc`)
- [ ] `provider/` tag present (threads + atomics)
- [ ] `domain/` tag present — exactly one
- [ ] `concept/` tag(s) present — one or more (skip for MOCs)
- [ ] Thread: `thread_id` field present (renamed from `uuid`)
- [ ] Thread: `intents:` field present if classifier confidence ≥ 0.7
- [ ] Atomic: filename follows `[Intent]_[Subject]_[Context].md`
- [ ] Atomic: Intent word is from the closed 7-value vocabulary
- [ ] No bare noise tags (`ai`, `rag`, `llm`, `dev`, `python`)
