---
status: CURRENT
category: ai-engineer-baseline
ttl_days: 90
last_reviewed: "2026-12-29"
replaces: "2023-2024 prompt-only tutorials, RAG-demo-only guides, and pre-MCP agent wrappers"
---

# AI Engineer Baseline (Late 2026)

> **Who this is for:** You already ship real software using AI coding agents (like Claude), and now you want to **own, debug, evaluate, and design** AI systems well enough to get hired as an **Applied AI / AI Engineer**.  
> **Rule:** Learn the *20% that survives model upgrades* first. Everything here maps to systems you already recognize.

---

## 1. The Big Mental Shift: Prompt → Context → Harness

| Era | Focus | Why it stopped being enough |
| :--- | :--- | :--- |
| **2022–2024** | **Prompt Engineering** | Clever wording tricks ("take a deep breath", persona fluff). Stronger models made most of these unnecessary. |
| **2025** | **Context Engineering** | Deciding *what* enters the context window (retrieval, memory, tool schemas, state, prompt caching). |
| **2026 (Now)** | **Harness Engineering** | Building the **control system around the model**: guides (instructions, constraints), **sensors (evals, tests, linters, traces)**, sandboxes, permissions, budgets, and failure-recovery loops. |

**Anchor to your own work:** Your `jarvis` and `jarvis-memory` repos are *real harnesses* in embryo. The gap between a demo and a hireable AI Engineer project is adding **measured evals, explicit failure handling, and cost/latency visibility**.

---

## 2. The 6 Pillars That Actually Get Hired (In Order)

### Pillar 1 — Model API Fundamentals (No Magic Frameworks First)
- Call **one** modern official SDK directly before touching orchestration frameworks:
  - Anthropic Messages API / Claude Agent SDK
  - OpenAI Responses API / OpenAI Agents SDK
  - Google unified `google-genai` SDK / Google ADK
- Master **structured outputs** (JSON Schema / Pydantic validation), **streaming**, **tool calling**, **timeouts/retries**, and **prompt caching** (huge cost/latency lever for multi-turn agents).
- Know when to use a **typed Decision API / decision model** (e.g., [OpenAI Decisions API](https://developers.openai.com/api/docs/guides/decisions) `POST /v1/decisions` GA on `gpt-6-luna`, or Google's `gemini-decision-2` in [A2UI Dec 2026](https://developers.googleblog.com/using-decision-models-with-a2ui/)) for binary checks, closed-set routing, and rubric scores — ~10× faster and strictly bounded vs. generative JSON calls, still requiring labeled holdout thresholds.
- **Build it naked:** Write one raw tool-calling loop (~60 lines) without any agent framework so you actually understand turns, tool errors, token limits, and stop conditions.

### Pillar 2 — Context, Memory & Retrieval (Your `jarvis-memory` Lens)
- Forget memorizing 10 vector DB names. Learn the **retrieval failure modes**:
  - Bad chunking loses meaning → test chunk boundaries & metadata.
  - Pure vector search misses exact IDs/keywords → use **hybrid search** (BM25 + embeddings) + **reranking**.
  - Too much retrieved context hurts quality ("lost in the middle" / context rot) → measure recall and keep context tight.
- For structured data, use **concept-first semantic contracts + AST-validated SQL** rather than dumping wide raw schemas into monolithic prompts ([Google ADK + MCP supply chain architecture, Dec 22 2026](https://developers.googleblog.com/how-google-builds-a-data-center-supply-chain-ai-platform-with-adk-and-mcp/)): pin snapshots, enforce `WHERE` rules, inject IAM tier from server-side session state (never selectable by the model), and keep exact math in Python/SQL.
- Know the difference between:
  - **Working context** (current turn messages + active tool results)
  - **Session state** (conversation/task checkpoints)
  - **Long-term memory** (facts/preferences extracted, pruned, and updated — never endlessly appended)

### Pillar 3 — The 3-Protocol Stack (Know *When* Each Applies)
Most interview confusion collapses once you see all three cleanly (both MCP and A2A now sit under the Linux Foundation's Agentic AI Foundation):

| Protocol | What it connects | Key mental model |
| :--- | :--- | :--- |
| **MCP** (Model Context Protocol) | Agent ↔ **Tools & Data** | Standardized tool/resource interface (expose **one** governed semantic layer to both chat apps and IDE coding agents). Spec **`2026-07-28`** made core **stateless HTTP** (`server/discover`, per-request `_meta`, **OAuth 2.1** auth, Streamable HTTP replacing legacy HTTP+SSE; Roots/Sampling/Logging deprecated; next spec planned **Mar 30, 2027**). **Gotcha:** SDKs don't auto-validate tool args against your schema — validate inside handlers ([MCP Blog, Dec 17 2026](https://blog.modelcontextprotocol.io/posts/swift-sdk-tier-1/)). |
| **A2A** (Agent2Agent) | Agent ↔ **Other Agents** | Cross-framework/org delegation via **Agent Card**, **Message**, and **Task lifecycle** (`submitted → working → completed/failed`). Use when a collaborator is stateful & reasons, not just a single stateless function. |
| **AG-UI** (Agent-User Interaction) | Agent Backend ↔ **Frontend UI** | Lightweight bi-directional event protocol syncing agent state, tool progress, streaming UI intents, and human-in-the-loop approvals. |

### Pillar 4 — Evals (The #1 Differentiator Between "Prompt Hacker" and "AI Engineer")
- **Why hiring managers care:** Anyone can make an agent work *once*. Almost nobody can prove a prompt/model change improved quality without breaking 12 other cases.
- **Public benchmarks don't substitute for yours:** [Trace audits (Dec 2026)](https://hamel.dev/blog/posts/benchmarks/) and [Google's harness-evolution notes](https://developers.googleblog.com/self-evolving-ai-in-practice-six-emerging-enterprise-patterns/) show widespread grader bugs and massive run-to-run variance (e.g., 47%–68% across 20 runs of an unchanged skill). Never rank models or changes off one-shot pass rates.
- Learn in this order:
  1. **Error analysis first:** Read 30–50 real traces. Categorize failures before writing metrics.
  2. **Deterministic checks:** Schema valid? Correct tool called? No leaked secret? Latency/cost under budget?
  3. **Golden dataset (20–50 cases) + variance check:** Versioned in Git, run via CI (`promptfoo` or plain `pytest`), with repeated runs and a small sealed holdout before trusting a win.
  4. **LLM-as-a-judge (only when calibrated):** Compare judge scores against *your own* human labels first; don't blindly trust a judge prompt.

### Pillar 5 — Observability, Cost & Reliability
- Log every LLM/tool span (OpenTelemetry / Langfuse or structured JSON logs): prompt version, model, tokens in/out, cached tokens, latency, tool errors, final outcome.
- Know your **guardrails**: input/output validation, prompt-injection defense (treat retrieved text & tool output as **untrusted data**, never instructions), rate limits, max-step budgets, and human approval for destructive tools.

### Pillar 6 — AI System Design (Interview Ready)
Be able to whiteboard a production flow in 5 boxes:
1. Request → validation / auth / rate limit
2. Context assembly (memory + hybrid retrieval + caching)
3. Agent loop (bounded turns + tool permissions + structured outputs)
4. Guardrails & human-in-the-loop approval gates
5. Traces → offline eval dataset → CI regression gate

---

## 3. Recommended Canonical Learning Repos (Verified Active Dec 2026)
- First-principles curriculum: [rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch)
- Official recipes (always freshest): [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) · [openai/openai-cookbook](https://github.com/openai/openai-cookbook) · [google-gemini/cookbook](https://github.com/google-gemini/cookbook)
- Evals & tracing: [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) · [langfuse/langfuse](https://github.com/langfuse/langfuse)
- Protocol specs: [modelcontextprotocol/modelcontextprotocol](https://github.com/modelcontextprotocol/modelcontextprotocol) · [a2aproject/A2A](https://github.com/a2aproject/A2A) · [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui)
