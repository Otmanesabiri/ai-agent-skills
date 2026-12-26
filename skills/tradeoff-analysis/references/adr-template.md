---
title: Architecture Decision Record (ADR) Template
impact: MEDIUM
tags: tradeoff-analysis, adr, architecture, documentation
---

# ADR Output Template

Use this compact format when the user wants to commit a `tradeoff-analysis` result directly into a repository (for example `docs/adr/0001-choice.md`).

```markdown
# ADR-XXXX: <Short Decision Title>

- **Status:** Proposed | Accepted | Superseded
- **Date:** YYYY-MM-DD
- **Decision makers:** <Names or team>

## Context
One short paragraph stating the problem, constraints, deadline/cost of delay, and must-haves.

## Options Considered
1. **Option A** — one-line summary
2. **Option B** — one-line summary
3. **Keep current / do nothing** — one-line summary

## Decision Matrix
| Criterion (Weight) | Option A | Option B | Keep current |
|--------------------|----------|----------|--------------|
| Criterion 1 (40)   | 4 — basis | 3 — basis | 2 — basis |
| Criterion 2 (35)   | 3 — basis | 5 — basis | 3 — basis |
| Criterion 3 (25)   | 4 — basis | 2 — basis | 5 — basis |
| **Weighted total** | **3.65** | **3.45** | **3.10** |

## Sensitivity & Reversibility
- **What flips the winner:** <Single weight or uncertain score that changes the outcome>
- **Reversibility:** <Switching cost, lock-in, migration effort>

## Decision
We choose **Option A** because <main reason>.

## Consequences
- **Accepted costs / tradeoffs:** <What we explicitly give up>
- **Follow-up actions:** <Owners and guardrails>
- **Revisit trigger:** <Concrete condition that invalidates this choice>
```

**Avoid:** Filling an ADR with vague prose that hides why the rejected options lost.

**Prefer:** Keeping weights, score bases, accepted tradeoffs and the revisit trigger explicit so future readers do not re-litigate the decision from scratch.
