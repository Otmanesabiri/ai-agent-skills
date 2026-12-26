---
title: Multi-Method Thinking Playbooks
impact: HIGH
tags: thinking-method-selector, workflows, playbooks, chaining
---

# Multi-Method Playbooks

Run **one skill at a time**, then offer the next step only if the first output opens a new decision. These sequences work well for complex engineering and product work:

| Situation | Recommended sequence | Why this order works |
|-----------|----------------------|----------------------|
| **Major architecture decision** | `first-principles-thinking` -> `tradeoff-analysis` -> `pre-mortem` | Strip inherited assumptions first, compare concrete options cleanly, then stress-test the winner before committing. |
| **Recurring production incident** | `five-whys` -> `systems-thinking` | Pin down the immediate root cause and guardrails, then map the broader feedback loops and incentives that keep recreating similar incidents. |
| **New feature or product bet** | `design-thinking` -> `prioritization` -> `pre-mortem` | Validate real user pain before scoping the MVP cut line and de-risking launch. |
| **Policy, pricing or incentive change** | `second-order-thinking` -> `ethical-thinking` -> `probabilistic-thinking` | Trace how people will adapt over time, check fairness/harm, then quantify odds and expected value before rolling out. |
| **Stuck strategy or team deadlock** | `six-thinking-hats` -> `strategic-thinking` | Separate emotions, facts and objections cleanly first, then converge on explicit bets and non-goals. |
| **Rough sizing into an investment bet** | `fermi-estimation` -> `probabilistic-thinking` | Establish order-of-magnitude scale first, then decide whether the expected value justifies the risk. |

**Avoid:** Running three frameworks inside one huge, unfocused reply.

**Prefer:** Completing the single highest-leverage skill for the immediate decision, then offering the exact next skill in the sequence.
