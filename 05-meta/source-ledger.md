---
status: CURRENT
category: meta-ledger
ttl_days: 90
last_reviewed: "2026-12-29"
---

# Source Ledger (Memory Across Runs)

> Stateless cloud automation runs read this file so they remember **why** sources were kept, demoted, promoted, or dropped — and never loop back to re-adding dead/noisy sources.

---

## Dropped / Rejected Sources (Do Not Re-Add Without New Evidence)

| Source | Type | Date | Decision | Evidence / Reason |
| :--- | :--- | :--- | :--- | :--- |
| `anthropics/courses` | GitHub Repo | 2026-12-28 | **DROPPED** | Upstream repo is officially `archived: true` (last pushed 2026-08-28). Replaced by `anthropics/claude-cookbooks` and official Claude docs. |
| `google-gemini/deprecated-generative-ai-python` | GitHub Repo / SDK | 2026-12-28 | **DROPPED** | EOL since Nov 2025. Replaced by `googleapis/python-genai` (`google-genai`). |
| `mlabonne/llm-course` | GitHub Repo | 2026-12-29 | **DROPPED** | Last pushed `2026-02-05` (326d inactive, no formal releases). Superseded by actively maintained `rohitg00/ai-engineering-from-scratch` (pushed `2026-12-28`) and official cookbooks. |
| `OpenAI News` RSS | Feed | 2026-12-29 | **REPLACED** | Mixed creative/PR announcements (*"Animating worlds"*, office openings) with dev updates. Replaced by `OpenAI Developer Blog` mirror (`Olshansk/rss-feeds/main/feeds/feed_openai_developer.xml`). |
| `Greenhouse:Enterpret` | Job Board | 2026-12-29 | **DROPPED** | `boards-api.greenhouse.io/v1/boards/enterpret/jobs` returned `HTTP 404` on live verification during PR #1 review. |

---

## Under Review (Watch Signal Yield Next 2–4 Runs)

| Source | Type | Added / Flagged | Why Watching |
| :--- | :--- | :--- | :--- |
| `Arbeitnow` | Job API | 2026-12-28 | Scanned 300 postings on run 1, `0` India/Global-Remote matches. **Drop** after next sensor run if yield stays `0`. |
| `Greenhouse:Vercel` & `Greenhouse:Razorpay` | Job Boards | 2026-12-28 | `0` matched roles on run 1 (81 / 24 postings). Give 1–2 more runs before pruning. |
| `Himalayas` & `Remotive` | Job APIs | 2026-12-28 | `0` matched roles on run 1 (20 / 10 postings). Re-check next run. |
| `Claude Blog` mirror | Feed | 2026-12-29 | Captures `claude.dev` playbooks alongside some marketing/customer posts. Watch signal-to-noise vs `Anthropic Engineering Blog`. |
| `a2ui-project/a2ui` | GitHub Repo | 2026-12-29 | `RISING` Apache-2.0 generative UI protocol (20.5k stars, pushed `2026-12-28`). Watch adoption alongside AG-UI & MCP Apps; don't overwrite baseline until `CANONICAL`. |
| New Greenhouse boards (`prodigal`, `karya`, `emergenceai`, `gitlab`) | Job Boards | 2026-12-29 | Live HTTP `200` verified during PR #1 review. Watch `source_stats` yield and prune `0`-yield boards after 2 runs. |
| New Ashby boards (`openai`, `sarvam`, `outmarket`, `applied`, `metaforms`) | Job Boards | 2026-12-29 | Live HTTP `200` verified during PR #1 review. Check `source_stats` yield across next runs. |

---

## High-Signal Core (Verified Dec 2026)

| Cluster | Sources | Role |
| :--- | :--- | :--- |
| **Protocols & Agent Specs** | `modelcontextprotocol/*`, `a2aproject/A2A`, `a2aproject/a2a-python`, `ag-ui-protocol/ag-ui`, `agentsmd/agents.md` | Ground-truth specs & breaking revisions (MCP + A2A now under Linux Foundation AAIF) |
| **Lab SDKs & Coding Agents** | `anthropics/claude-agent-sdk-python`, `anthropics/claude-code`, `anthropics/claude-cookbooks`, `openai/openai-agents-python`, `openai/codex`, `openai/openai-cookbook`, `google/adk-python`, `googleapis/python-genai`, `google-gemini/gemini-cli`, `google-gemini/cookbook`, `github/spec-kit` | Direct lab direction & workflow shifts |
| **Lab Engineering Feeds** | `Anthropic Engineering Blog` & `OpenAI Developer Blog` (via actively maintained `Olshansk/rss-feeds`), `Model Context Protocol Blog`, `Google Developers Blog` | Engineering depth without PR fluff |
| **Evals & Observability** | `promptfoo/promptfoo`, `langfuse/langfuse` | Production reliability & harness layer |
| **Practitioners (Tier 2)** | Simon Willison, Hamel Husain, Eugene Yan, Chip Huyen, Lilian Weng, Addy Osmani | Real production tradeoffs & early soft-obsolescence signals |
| **Job Signal Leaders** | Greenhouse: `anthropic`, `databricks` (+ newly added India boards under review); Ashby: `openai`, `sarvam` (+ newly added under review) | High-density real AI Engineering JDs |
