# Example: Second-Order Thinking (light path)

Illustrative case. All details are invented.

**User:** "We want to tie engineering bonuses to the number of pull requests merged per sprint so delivery speeds up. What happens next?"

**Proposed action:** Tie individual engineer bonuses to merged PR count per sprint.
**Horizons:** 2 weeks (1st order), 3 months (2nd order), 12 months (3rd order).
**Pass:** First-order, Second-order, Third-order, Incentive check, Verdict.

**Consequence chain**

| Order & horizon | Effect | Tag | Mechanism |
|-----------------|--------|-----|-----------|
| 1st (2 weeks) | Merged PR count jumps ~40%. | `[PROJECTED]` | Engineers split work into smaller PRs and push trivial cleanups first. |
| 1st (2 weeks) | Leadership sees faster-looking throughput charts. | `[PROJECTED]` | Dashboard measures PR count, not user value delivered. |
| 2nd (3 months) | Complex refactors, bug investigations and mentoring stall. | `[PROJECTED]` | High-leverage tasks yield few PRs and hurt individual bonus scores. |
| 2nd (3 months) | Code review queue clogs with micro-PRs and rubber-stamping. | `[PROJECTED]` | Reviewers face volume pressure and reciprocate quick approvals. |
| 3rd (12 months) | Defect rates rise and senior engineers leave. | `[OBSERVED]` | Precedent in metric-gamed teams: quality erodes while top problem-solvers resent shallow scoring. |
| 3rd (12 months) | Feature lead time gets worse despite higher PR counts. | `[PROJECTED]` | Rework and fragmented changes slow end-to-end delivery. |

**Incentive check**
- Goodhart's Law bites immediately: optimizing PR count rewards splitting one logical change into five PRs and avoiding hard, cross-cutting work.

**Verdict and guardrails**
- **Net trajectory:** Short-term optics gain for severe long-term delivery and retention pain.
- **Decision:** Reject individual PR-count bonuses. Instead, track team-level cycle time paired with change-failure rate and customer-facing outcomes.
- **Watch metrics:** If any delivery metric is introduced, monitor review depth and production rollback rate monthly as counter-metrics.
