---
status: CURRENT
category: meta-ledger
ttl_days: 90
last_reviewed: "2026-12-28"
---

# Source Ledger (Memory Across Runs)

> Stateless cloud automation runs read this file so they remember **why** sources were kept, demoted, promoted, or dropped — and never loop back to re-adding dead/noisy sources.

---

## Dropped / Rejected Sources (Do Not Re-Add Without New Evidence)

| Source | Type | Date | Decision | Evidence / Reason |
| :--- | :--- | :--- | :--- | :--- |
| `anthropics/courses` | GitHub Repo | 2026-12-28 | **DROPPED** | Upstream repo is officially `archived: true` (last pushed 2026-08-28). Replaced by `anthropics/claude-cookbooks` and official Claude docs. |
| `google-gemini/deprecated-generative-ai-python` | GitHub Repo / SDK | 2026-12-28 | **DROPPED** | EOL since Nov 2025. Replaced by `googleapis/python-genai` (`google-genai`). |

---

## Under Review (Watch Signal Yield Next 2–4 Runs)

| Source | Type | Added / Flagged | Why Watching |
| :--- | :--- | :--- | :--- |
| `Arbeitnow` | Job API | 2026-12-28 | Scanned 300 postings on initial run, mostly EU/Germany-focused. Check `source_stats` next 2 runs; **drop** if matched India/Global-Remote AI Engineer count stays `0`. |
| `mlabonne/llm-course` | GitHub Repo | 2026-12-28 | Last pushed `2026-02-05` (>320 days ago as of Dec 2026). Keep briefly for reference, or **drop** if no updates and `rohitg00/ai-engineering-from-scratch` covers everything fresher. |
| `OpenAI News` RSS | Feed | 2026-12-28 | Mixes product/creative announcements (e.g. *"Animating worlds"*) with real engineering shifts. Filter by technical relevance rather than blindly surfacing top entries — or replace with a pure developer/API changelog feed if available. |
| `Razorpay` Greenhouse | Job Board | 2026-12-28 | Verify whether it consistently posts Applied AI / AI Engineer roles in `source_stats`; expand with more active India AI product companies if sparse. |

---

## High-Signal Core (Verified Dec 2026)

| Cluster | Sources | Role |
| :--- | :--- | :--- |
| **Protocols & Agent Specs** | `modelcontextprotocol/*`, `a2aproject/A2A`, `a2aproject/a2a-python`, `ag-ui-protocol/ag-ui`, `agentsmd/agents.md` | Ground-truth specs & breaking revisions |
| **Lab SDKs & Coding Agents** | `anthropics/claude-agent-sdk-python`, `anthropics/claude-code`, `anthropics/claude-cookbooks`, `openai/openai-agents-python`, `openai/codex`, `openai/openai-cookbook`, `google/adk-python`, `googleapis/python-genai`, `google-gemini/gemini-cli`, `google-gemini/cookbook`, `github/spec-kit` | Direct lab direction & workflow shifts |
| **Evals & Observability** | `promptfoo/promptfoo`, `langfuse/langfuse` | Production reliability & harness layer |
| **Practitioners (Tier 2)** | Simon Willison, Hamel Husain, Eugene Yan, Chip Huyen, Lilian Weng, Addy Osmani | Real production tradeoffs & early soft-obsolescence signals |
| **Job Signal Leaders** | Greenhouse: `anthropic`, `databricks`, `vercel` (+ add active India AI orgs as discovered) | High-density real AI Engineering JDs |
