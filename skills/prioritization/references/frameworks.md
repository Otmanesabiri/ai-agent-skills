---
title: Prioritization Frameworks Selection Guide
impact: HIGH
tags: prioritization, rice, ice, moscow, wsjf, eisenhower
---

# Prioritization Frameworks Guide

Match framework precision to input quality. Heavy scoring on weak guesses produces false confidence.

| Framework | Formula / rule | Best when | Watch out for |
|-----------|----------------|-----------|---------------|
| **RICE** | `(Reach * Impact * Confidence) / Effort` | Product roadmaps with real usage numbers and effort estimates | Effort optimism; comparing different time windows for Reach |
| **ICE** | `Impact * Confidence * Ease` (each 1-10) | Fast ranking of growth experiments or early ideas with sparse data | Subjective scales drifting across scorers; calibrate anchors first |
| **MoSCoW** | Must / Should / Could / Won't | Fixed launch date or MVP scope negotiation | Everything marked "Must" — cap Musts at ~60% of capacity |
| **Impact-Effort 2x2** | Quick wins, Big bets, Fill-ins, Avoid | Small list (<= 12 items) during live team triage | Ignoring sequencing dependencies between a fill-in and a big bet |
| **Eisenhower** | Urgent x Important (Do / Schedule / Delegate / Drop) | Personal or operational task triage | Confusing noisy pings (urgent-feeling) with truly important work |
| **WSJF** *(optional)* | `Cost of Delay / Job Duration` | Engineering backlogs where delay cost varies sharply (deadlines, SLAs, risk) | Hard to estimate Cost of Delay without agreed business tiers |

## Calibration tips

- **Anchor the scale before scoring:** Agree on one concrete example of Impact = 1 vs Impact = 3 before rating the full list.
- **Treat close scores as ties:** Any spread under ~10-15% is noise when inputs are estimated; break ties on dependencies, risk reduction, and learning speed.
- **Always name the Not-Doing list:** A cut line only protects capacity when deferred items are stated explicitly.

**Avoid:** Running RICE with invented Reach numbers to make a subjective preference look quantitative.

**Prefer:** Picking the lightest framework supported by real inputs and tagging every guess `[ESTIMATED]`.
