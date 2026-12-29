---
status: CURRENT
category: swaps
ttl_days: 90
last_reviewed: "2026-12-29"
---

# Stop Doing → Start Doing

> **This file is the heart of the repo.** Every time something goes stale, it moves into the left column with the **actual replacement** and **why** — verified against primary sources.

---

## A. Development Workflow Swaps (Current Role)

| Stop Doing (Old / Substandard Habit) | Start Doing (Canonical Late 2026) | Why | 20-Min Practice |
| :--- | :--- | :--- | :--- |
| **Vibe-coding features** straight from a 2-line prompt | **Spec-driven loop:** 1-page spec → plan review → tests → code → diff review | Prevents AI over-engineering, hidden bugs, and code you can't explain | Write a 10-line spec with 2 non-goals before your next Claude prompt |
| Repeating project rules inside every chat | Maintain one short, honest **`AGENTS.md`** in every repo | Open standard across coding agents; cuts drift & stale choices | Add a 20-line `AGENTS.md` (build/test commands + banned patterns) to one repo |
| **Stuffing `AGENTS.md`/`CLAUDE.md`** with folder maps, `IMPORTANT`/`MUST` shouting, and hard "never do X" prose *(fading)* | Keep only repo-invisible context in `AGENTS.md`; enforce zero-exception rules via **hooks, deny rules, sandboxes, and CI** | Frontier models over-comply with emphatic prose and still aren't deterministic; audit & prune rules on model upgrades ([claude.dev, Dec 16 2026](https://claude.dev/blog/rethinking-claude-code-best-practices/)) | Delete 3 lines an agent can read from code; move 1 hard rule (e.g., `.env` deny) into harness config |
| Accepting "looks good!" from an AI without proof | Require **executable checks** (tests, linter, build) before calling a task done | Agents sound confident even when broken | Ask Claude to write 3 failing tests for edge cases *before* fixing a bug |
| Reviewing AI output by skimming prose summaries | **Read the diff & trace error paths** (timeouts, auth, external SDK calls) | Catch silent failures and deprecated libraries | Audit 1 file Claude wrote in `jarvis` or `meta-template` |
| Dumping huge multi-file rewrites in one prompt | **Small vertical slices** + clean commits | Keeps you owning the architecture and makes rollbacks trivial | Split your next task into 3 commits, each verifiable on its own |

---

## B. AI Engineering Technical Swaps (Verified Deprecations & Soft Obsolescence as of Dec 2026)

| Stop Doing (Stale / Deprecated / Fading) | Start Doing (Current Standard) | Verified Why / Date |
| :--- | :--- | :--- |
| Using **`google-generativeai`** Python SDK | Use unified **`google-genai`** SDK (`from google import genai`) | Old SDK reached EOL in Nov 2025; deprecated by Google |
| Using OpenAI **`Assistants API`** (`openai.beta.assistants`) | Use OpenAI **Responses API** + **OpenAI Agents SDK** | Assistants API was officially sunset on **August 26, 2026** |
| Building **stateful persistent-connection MCP servers** from 2024/2025 tutorials | Follow **MCP `2026-07-28` spec** (stateless request/response core, OAuth 2.0/OIDC auth, versioned extensions) | Major spec revision adopted July 2026; breaks legacy stateful assumptions |
| Linking/studying **`anthropics/courses`** as a live repo | Use **`anthropics/claude-cookbooks`** + official Claude platform/agent docs | `anthropics/courses` is **archived** (last pushed Aug 28, 2026) |
| Chasing **prompt-phrasing hacks** ("you are a 10x genius", manual CoT tricks) | **Context & Harness Engineering + Evals** (clean data/tools, structured outputs, prompt caching, regression checks) | Frontier models absorb basic phrasing tricks; system harnesses win in production |
| **Over-scaffolded agent harnesses** (mandatory sub-agent org charts, per-tool reviewer models, `"double-check your work"` rituals) *(fading)* | **Unhobble for frontier models:** simple general tools (shell/SQL), goal + end-state check, real time/token budgets; prune old patches when upgrading models | Anthropic's [Dec 8, 2026 benchmark](https://claude.dev/blog/unhobbling-agent-harnesses/) showed rituals (+23%), per-tool reviewers (+89%), and forced delegation (+55%) raised cost with zero accuracy gain |
| **Using a full generative LLM + JSON schema** for yes/no checks, closed-set routing, or rubric scoring *(fading)* | Use a **Decision API / decision model** (`Predicate` / `Choice` / `Score` returning probabilities); save generative structured outputs for open-ended extraction | [OpenAI Decisions API (GA)](https://developers.openai.com/api/docs/guides/decisions) is ~10× faster than Responses API; [Google `gemini-decision-2` (Dec 2026)](https://developers.googleblog.com/using-decision-models-with-a2ui/) used 12× fewer input tokens at 93.8% parity |
| **Dumping wide raw DB schemas into a prompt** and hoping the LLM infers joins, filters & math *(fading)* | **Concept-first semantic contracts** + AST-validated SQL (`sqlglot`) + server-side IAM tier; exact math in Python/SQL; expose once via **Remote MCP** | Prevents hallucinated joins, missing snapshot filters, and prompt-controlled permissions ([Google ADK + MCP, Dec 22 2026](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/)) |
| Calling **"RAG" = chunk PDF + dump into vector DB** | **Hybrid search (keyword + vector) + reranking + retrieval evals** | Naive vector-only RAG fails on exact IDs, acronyms, and noisy corpora |
| Treating **every multi-step flow as a complex multi-agent swarm** | Start with **one well-tooled agent or deterministic workflow**; add agents/A2A *only* when boundaries genuinely require it | Simpler loops are cheaper, faster, easier to debug, and win in production |
| Evaluating LLM outputs by **"eyeballing 3 chats"** or trusting single public leaderboard scores | **Versioned golden eval set (20–50 cases)** run in CI (`promptfoo` / `pytest`) with trace review & repeated runs | Eyeballing misses regressions; public benchmarks suffer grader bugs and wide run-to-run variance ([Hamel Husain, Dec 17 2026](https://hamel.dev/blog/posts/benchmarks/)) |
| Using an **LLM judge without checking it** | Hand-label 30 examples first and measure judge agreement before trusting it | Uncalibrated judges hallucinate quality and reinforce bias |
| Passing **untrusted retrieved text / web pages** directly next to system rules | Separate instructions from untrusted data, validate tool args (SDKs don't auto-validate MCP input schemas!), enforce **least-privilege tool permissions** | Prompt injection is an architectural boundary issue, not a wording issue ([MCP Blog, Dec 17 2026](https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/)) |
