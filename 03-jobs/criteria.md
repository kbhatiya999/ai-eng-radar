---
status: CURRENT
category: job-criteria
ttl_days: 90
last_reviewed: "2026-12-28"
---

# AI Engineer Job Search Criteria

## Target Roles (Transition-Friendly)
- **Applied AI Engineer**
- **AI Engineer / AI Software Engineer**
- **LLM Engineer / GenAI Engineer**
- **Agentic AI Engineer**
- **Forward Deployed / AI Platform Engineer** (when heavy on building, not pure sales)

## Target Geography
- **India hubs:** Bengaluru, Hyderabad, Pune, Mumbai, Gurugram/Noida/Delhi NCR, Chennai
- **Remote-Global / Worldwide / APAC** (explicitly excludes US-only / EU-only / UK-only / citizenship-gated roles)

## Automatic Skip List
- PhD / Research Scientist / Postdoc / Pure robotics or CV research
- Sales / Account Executive / Recruiter / Prompt Writer / Data Annotator
- Thin wrapper / "copy-paste prompts into no-code" roles with no real software engineering
- Staff / Principal / Director roles (deprioritized while transitioning from AI-assisted dev to owning AI Engineer)

## Scoring Buckets (Implemented in `scripts/fetch_jobs.py`)
| Bucket | Score | Meaning |
| :--- | :---: | :--- |
| **Apply Now** | `>= 60` | Strong title + region + production AI signals (`evals`, `agents`, `rag`, `mcp`, `tracing`, `guardrails`). Prioritize interview prep & direct application. |
| **Stretch** | `35–59` | Relevant role with skill gaps or slightly higher seniority. Use its repeating JD keywords to guide your weekly learning. |
| **Skip** | `< 35` | Poor fit, non-target region, or low engineering depth. |

## Honest Readiness Gate (Before Mass-Applying)
Wait until you can do **all 3 without AI carrying the core logic**:
1. Build & explain a raw LLM tool-calling loop with error handling and structured outputs.
2. Explain a retrieval + memory system's failure modes (e.g., your own `jarvis-memory` rebuilt cleanly) with hybrid search.
3. Show **1 small public project with an automated eval suite + trace logs** and walk through what broke and how you fixed it.
