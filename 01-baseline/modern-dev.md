---
status: CURRENT
category: modern-dev-baseline
ttl_days: 90
last_reviewed: "2026-12-29"
replaces: "Ad-hoc vibe coding, copy-pasting snippets from chat, and unverified AI-generated PRs"
---

# Modern Software Developer Baseline (Late 2026)

> **The honest truth:** Using Claude/Codex/Gemini CLI to write code is normal now.  
> What separates a replaceable developer from a strong **AI-native engineer** is **owning the spec, the architecture, the verification, and the debugging** — instead of rubber-stamping plausible-looking code.

---

## 1. The Shift in What a Developer Actually Does

| Used to take most of your day | Now commoditized by agents | What matters *more* now |
| :--- | :--- | :--- |
| Typing boilerplate & syntax | Agents generate fast | **Spec clarity** — defining exact behavior, edges, and non-goals |
| Searching StackOverflow for API snippets | Agents synthesize docs (sometimes stale!) | **Freshness verification** — spotting deprecated SDKs & hallucinated flags |
| Manual one-off smoke testing | Easy to skip under speed | **Automated verification gates** — tests, linters, type checks, evals |
| Reading line-by-line during coding | Reviewing large AI diffs | **Architecture boundaries & invariants** — keeping code modular & debuggable |

---

## 2. The 5-Step Spec-Driven Loop (Replace "Vibe Coding")

Use this on **every real feature** (adapted from `AGENTS.md`, `github/spec-kit`, and modern agentic workflows):

1. **Write a 1-page spec BEFORE prompting for code.**
   - Numbered requirements (what it *must* do)
   - Explicit **out-of-scope** items (stops agents from over-engineering!)
   - At least **1 misuse/failure case** (timeouts, bad input, auth bypass)
2. **Keep `AGENTS.md` short — enforce hard rules in the harness, not prose.**
   - Put *only* what the agent can't discover by reading the repo (build/test commands, hidden gotchas, decisions not in code). Prune stale model workarounds, folder maps, and `IMPORTANT`/`MUST` shouting whenever models upgrade ([Claude Code best practices, Dec 2026](https://code.claude.com/docs/en/best-practices)).
   - Zero-exception rules (*never read `.env`, always pass typecheck*) belong in **deterministic hooks, deny rules, sandboxes, and CI** — not repeated in prompt prose.
3. **Ask for a plan first — give the goal + scoring check, not rigid step recipes.**
   - Interrupt bad assumptions early (unnecessary abstractions, new dependencies, deprecated APIs). When a measurable test/score exists, state the outcome & pass bar and let frontier models pick the implementation path ([claude.dev playbook, Dec 21 2026](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)).
4. **Require executable proof — and scope how much checking to run.**
   - At least one automated test per requirement, plus typecheck/lint/build passing. Newer models over-check and defer blindly to other bots by default: specify *"run changed tests once; full suite once at the end"* and *"think independently — don't blindly obey other agents"*.
5. **Review diffs like a tech lead — not a cheerleader.**
   - Check security boundaries, error handling, state mutations, hidden side effects, and whether *you* can explain every file in 2 minutes.

---

## 3. Spotting When an AI Agent Leads You Astray

Because LLMs are trained on older code, they routinely output **stale or subtly broken patterns**. Always check:
- **Deprecated SDK imports** (e.g., an agent suggesting retired packages or old API shapes — cross-check official docs/changelogs!).
- **Swallowed errors** (`try: ... except: pass` or silent fallbacks that hide real bugs).
- **Over-engineering** (3 wrapper classes and a factory for a 40-line task).
- **Missing edge cases** (empty list, expired token, rate limit, partial network failure).
- **Hardcoded secrets or unsafe tool execution** (shell injection, unrestricted file paths, trusting LLM output as SQL/HTML).

---

## 4. Repo Hygiene for Agentic Development
- **Small, cohesive files** with clear interfaces (agents perform dramatically better in clean codebases than giant monolith files).
- **Fast local feedback commands** (`pytest`, `npm test`, `ruff`, `tsc`) so the agent can self-verify in a loop.
- **Git Discipline:** Small branches, readable commits, atomic PRs. Never let an agent rewrite 30 files in one unreviewable dump.

---

## 5. Durable Fundamentals That Never Go Stale
Even as models jump versions every few months, these keep compounding:
- **Data structures, HTTP/REST/WebSockets, auth (OAuth/OIDC/JWT), and SQL**
- **Debugging from first principles** (reproduce → isolate → hypothesize → inspect logs/state → verify fix)
- **Distributed failure modes** (timeouts, retries, idempotency, rate limits, backpressure)
- **Security & trust boundaries** (least privilege, secret handling, treating external/LLM data as untrusted)
- **Product judgment** (knowing what *not* to build)
