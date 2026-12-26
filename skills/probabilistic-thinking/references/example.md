# Example: Probabilistic Thinking (light path)

Illustrative case. All details are invented.

**User:** "A prospect wants a custom SSO integration before signing a $60k/year contract. It takes 2 engineering weeks ($10k cost). They had one enthusiastic demo call. Should we build it before they sign?"

**Question or bet:** Will the prospect sign the $60k annual contract within 60 days if we build custom SSO first?
**Decision it informs:** Build SSO upfront, require a signed LOI/deposit first, or pass.
**Pass:** Base rate, Update, Expected value, Asymmetry, Decision.

**1. Base rate (outside view)**
- Reference class: mid-market deals at our company after a single positive demo with a custom feature request. Historical close rate: **20%** `[BASE RATE: CRM last 12 months, n=25]`.

**2. Evidence update (inside view)**

| Signal | Direction | Diagnostic strength | Updated odds |
|--------|-----------|---------------------|--------------|
| Enthusiastic champion on demo call | raises slightly | weak (champions often like demos even when procurement stalls) | 25% `[ESTIMATED]` |
| No economic buyer or security team met yet | lowers | moderate (hidden blockers kill many enterprise deals) | 15-20% `[ESTIMATED]` |

**3. Expected value (building upfront, cost = -$10k)**
- Using 20% posterior close probability (and 15% low bound):
  - Signs (20%): +$60k - $10k = +$50k
  - Does not sign (80%): -$10k (assuming SSO is non-reusable)
  - `EV = 0.20 * $50k + 0.80 * (-$10k) = +$10k - $8k = +$2k` (at 15% odds: `EV = -$1k`).
- Because the EV hovers near zero, the bet is fragile.

**4. Asymmetry and value of information**
- No ruin risk, but high opportunity cost for 2 engineering weeks.
- Cheap information test: ask for a signed order form with a 30-day delivery contingency (or a $5k paid pilot). If they agree, close odds jump above 75%, raising EV to `+$35k`.

**5. Decision and calibration**
- **Forecast:** 15-20% close probability; EV between `-$1k` and `+$2k`.
- **Recommended move:** Do **not** build speculatively. Offer a binding contract contingent on SSO delivery within 3 weeks (or a paid pilot).
- **Update trigger:** Economic buyer joins the next call and signs a conditional order form (moves odds to >= 75%, making the build a clear yes).
