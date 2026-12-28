---
status: CURRENT
category: swaps
ttl_days: 90
last_reviewed: "2026-12-28"
---

# Stop Doing → Start Doing

> **This file is the heart of the repo.** Every time something goes stale, it moves into the left column with the **actual replacement** and **why** — verified against primary sources.

---

## A. Development Workflow Swaps (Current Role)

| Stop Doing (Old / Substandard Habit) | Start Doing (Canonical Late 2026) | Why | 20-Min Practice |
| :--- | :--- | :--- | :--- |
| **Vibe-coding features** straight from a 2-line prompt | **Spec-driven loop:** 1-page spec → plan review → tests → code → diff review | Prevents AI over-engineering, hidden bugs, and code you can't explain | Write a 10-line spec with 2 non-goals before your next Claude prompt |
| Repeating project rules inside every chat | Maintain one short, honest **`AGENTS.md`** in every repo | Open standard across coding agents; cuts drift & stale choices | Add a 20-line `AGENTS.md` (build/test commands + banned patterns) to one repo |
| Accepting "looks good!" from an AI without proof | Require **executable checks** (tests, linter, build) before calling a task done | Agents sound confident even when broken | Ask Claude to write 3 failing tests for edge cases *before* fixing a bug |
| Reviewing AI output by skimming prose summaries | **Read the diff & trace error paths** (timeouts, auth, external SDK calls) | Catch silent failures and deprecated libraries | Audit 1 file Claude wrote in `jarvis` or `meta-template` |
| Dumping huge multi-file rewrites in one prompt | **Small vertical slices** + clean commits | Keeps you owning the architecture and makes rollbacks trivial | Split your next task into 3 commits, each verifiable on its own |

---

## B. AI Engineering Technical Swaps (Verified Deprecations as of Dec 2026)

| Stop Doing (Stale / Deprecated) | Start Doing (Current Standard) | Verified Why / Date |
| :--- | :--- | :--- |
| Using **`google-generativeai`** Python SDK | Use unified **`google-genai`** SDK (`from google import genai`) | Old SDK reached EOL in Nov 2025; deprecated by Google |
| Using OpenAI **`Assistants API`** (`openai.beta.assistants`) | Use OpenAI **Responses API** + **OpenAI Agents SDK** | Assistants API was officially sunset on **August 26, 2026** |
| Building **stateful persistent-connection MCP servers** from 2024/2025 tutorials | Follow **MCP `2026-07-28` spec** (stateless request/response core, OAuth 2.0/OIDC auth, versioned extensions) | Major spec revision adopted July 2026; breaks legacy stateful assumptions |
| Linking/studying **`anthropics/courses`** as a live repo | Use **`anthropics/claude-cookbooks`** + official Claude platform/agent docs | `anthropics/courses` is **archived** (last pushed Aug 28, 2026) |
| Chasing **prompt-phrasing hacks** ("you are a 10x genius", manual CoT tricks) | **Context & Harness Engineering + Evals** (clean data/tools, structured outputs, prompt caching, regression checks) | Frontier models absorb basic phrasing tricks; system harnesses win in production |
| Calling **"RAG" = chunk PDF + dump into vector DB** | **Hybrid search (keyword + vector) + reranking + retrieval evals** | Naive vector-only RAG fails on exact IDs, acronyms, and noisy corpora |
| Treating **every multi-step flow as a complex multi-agent swarm** | Start with **one well-tooled agent or deterministic workflow**; add agents/A2A *only* when boundaries genuinely require it | Simpler loops are cheaper, faster, easier to debug, and win in production |
| Evaluating LLM outputs by **"eyeballing 3 chats"** | **Versioned golden eval set (20–50 cases)** run in CI (`promptfoo` / `pytest`) | Eyeballing misses silent regressions when models or prompts change |
| Using an **LLM judge without checking it** | Hand-label 30 examples first and measure judge agreement before trusting it | Uncalibrated judges hallucinate quality and reinforce bias |
| Passing **untrusted retrieved text / web pages** directly next to system rules | Separate instructions from untrusted data, validate tool args, enforce **least-privilege tool permissions** | Prompt injection is an architectural boundary issue, not a wording issue |
