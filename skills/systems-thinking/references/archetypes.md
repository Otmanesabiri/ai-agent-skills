---
title: System Archetypes Reference
impact: HIGH
tags: systems-thinking, feedback-loops, archetypes, delays
---

# Common System Archetypes

Use this sheet when a problem keeps recurring despite repeated fixes. Match the pattern, then target the structural leverage point rather than pushing harder on the symptom.

| Archetype | Loop shape | Classic symptom | Structural lever |
|-----------|------------|-----------------|------------------|
| **Fixes that Fail** | Quick fix relieves symptom (B), but creates a delayed side effect that worsens the root problem (R). | Hotfixes pile up into fragile code that causes more outages. | Treat the delayed side effect explicitly; budget root-cause paydown alongside emergency patches. |
| **Shifting the Burden** | Symptomatic relief (B1) is fast; fundamental fix (B2) is slow. Relying on B1 erodes capability for B2 (R). | Manual ops scripts replace automated testing until nobody dares refactor. | Cap symptomatic interventions and measure investment in the fundamental capability. |
| **Limits to Growth** | Reinforcing engine (R) hits a delayed balancing constraint (B). | Feature velocity stalls as test suite time or review bottlenecks saturate. | Stop pushing the growth engine; remove or widen the limiting constraint first. |
| **Eroding Goals** | Gap between goal and reality is closed by lowering the goal (B2) instead of fixing reality (B1). | "Acceptable" p99 latency or flaky test rate drifts upward every quarter. | Anchor standards externally (user SLAs, error budgets) and track drift visibly. |
| **Tragedy of the Commons** | Individual actors maximize local gain (R) from a shared resource until the shared pool degrades for all (B). | Every team adds heavy cron jobs to one shared DB until everyone times out. | Make shared-resource usage visible per actor, add quotas, or isolate pools. |
| **Success to the Successful** | Early winner gets more resources (R1), starving the alternative (R2) regardless of merit. | One flagship team gets all platform priority while internal tooling decays. | Set protected baseline budgets and re-evaluate allocation periodically. |

**Avoid:** Naming an archetype without mapping the concrete stocks, flows and delays in the user's actual system.

**Prefer:** Identifying the specific loops first, then using the matching archetype to explain why naive pushes backfire and which rule or information flow to change.
