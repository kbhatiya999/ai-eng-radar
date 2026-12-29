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
| `Arbeitnow` | Job API | 2026-12-29 | **DROPPED** | Scanned 300 EU-skewed postings across consecutive runs with `0` India/Global-Remote matches. |
| `Himalayas` & `Remotive` | Job APIs | 2026-12-29 | **DROPPED** | Yielded `0` matching India/Global-Remote AI roles across consecutive runs (20 / 10 raw postings). |
| `Greenhouse:Vercel` | Job Board | 2026-12-29 | **DROPPED** | Yielded `0` matches across consecutive runs (81 postings; remote roles currently US/AU-only support/security). |

---

## Under Review (Watch Signal Yield Next 2–4 Runs)

| Source | Type | Added / Flagged | Why Watching |
| :--- | :--- | :--- | :--- |
| `Greenhouse:Razorpay` | Job Board | 2026-12-28 | `0` matched AI-engineer IC roles (24 postings), but does list `Product Manager II - AI` in Bengaluru — keep 1 more run. |
| `Ashby:Sarvam` | Job Board | 2026-12-29 | `50` live India postings (`MLOps`, `AI Infrastructure`, `Model API Platform`, `Agent Solutions Lead`); `0` matches only because `ROLE_KEYWORDS` stays tight on IC Applied AI titles. Re-check next run. |
| `Ashby:Applied Intuition` | Job Board | 2026-12-29 | `234` live postings, `0` India AI-engineer matches this run. Re-check next run before dropping. |
| `Claude Blog` mirror | Feed | 2026-12-29 | Mixed signal this run: caught `Getting the most out of Opus 5.6` playbook alongside `Claude 3D Builds` creative fluff (1/5 noise). Watch 1–2 more runs. |
| `Google Developers Blog` RSS | Feed | 2026-12-29 | Strong engineering depth (`ADK + MCP`, `A2UI`), but neither `/rss/` nor `/feeds/posts/default` includes `pubDate`, so `fetch_radar.py` labels items `recent` without date cutoff. Harmless at 20 items — don't mistake for a parser bug. |
| `a2ui-project/a2ui` | GitHub Repo | 2026-12-29 | `RISING` Apache-2.0 generative UI protocol (20.6k stars, pushed `2026-12-29`). `a2ui-agent-experimental` pairs with decision models (`gemini-decision-2`). Keep watching until non-experimental. |
| `WebMCP` (proposed browser API) | Standard Watch | 2026-12-29 | `RISING` proposed API letting websites expose agent tools (e.g., `message_agent`) to browser assistants ([OpenAI Dec 21 2026](https://developers.openai.com/blog/webmcp-with-dots)). Watch adoption; don't promote to baseline yet. |

---

## High-Signal Core (Verified Dec 2026)

| Cluster | Sources | Role |
| :--- | :--- | :--- |
| **Protocols & Agent Specs** | `modelcontextprotocol/*`, `a2aproject/A2A`, `a2aproject/a2a-python`, `ag-ui-protocol/ag-ui`, `agentsmd/agents.md` | Ground-truth specs & breaking revisions (MCP + A2A now under Linux Foundation AAIF; MCP next spec target **Mar 30, 2027**) |
| **Lab SDKs & Coding Agents** | `anthropics/claude-agent-sdk-python`, `anthropics/claude-code`, `anthropics/claude-cookbooks`, `openai/openai-agents-python`, `openai/codex`, `openai/openai-cookbook`, `google/adk-python`, `googleapis/python-genai`, `google-gemini/gemini-cli`, `google-gemini/cookbook`, `github/spec-kit` | Direct lab direction & workflow shifts |
| **Lab Engineering Feeds** | `Anthropic Engineering Blog` & `OpenAI Developer Blog` (via `Olshansk/rss-feeds`), `Model Context Protocol Blog`, `Google Developers Blog` | Engineering depth without PR fluff |
| **Evals & Observability** | `promptfoo/promptfoo`, `langfuse/langfuse` | Production reliability & harness layer |
| **Practitioners (Tier 2)** | Simon Willison, Hamel Husain, Eugene Yan, Chip Huyen, Lilian Weng, Addy Osmani | Real production tradeoffs & early soft-obsolescence signals |
| **Job Signal Leaders** | Greenhouse: `anthropic`, `databricks`, `prodigal`, `karya`, `emergenceai`, `gitlab`; Ashby: `openai`, `outmarket`, `metaforms`, **`lyric`**, **`certa`** (added Dec 29 2026, live Bengaluru/India Applied AI roles) | High-density real AI Engineering JDs |
