# A/B testing in plain English

**What is it?** Show version A (control) to some users and version B (treatment) to others, then compare one metric. Randomisation makes the groups alike, so a difference can be blamed on the change.

## The 8-step recipe
1. **Problem** - find the leak with funnel analysis (CampusSwap: 71.4% of contacted sellers never sell).
2. **Hypothesis** - "If students can save and shortlist items, more inquiries end in a sale."
3. **Design** - control, treatment, target users, the one change being tested.
4. **Metrics** - one primary KPI (inquiry-to-sale), supporting metrics (sell-through, week-1 retention, time to sell), guardrails (fee revenue).
5. **Sample size** - decide before starting (power analysis).
6. **Run** - random split, no peeking, same time window.
7. **Analyse** - effect size, p-value, confidence interval, segments.
8. **Decide** - implement, modify or reject.

## Words to remember
| Term | Meaning |
|---|---|
| Null hypothesis (H0) | No difference between A and B |
| p-value | Chance of a result this extreme if H0 were true; small = surprising |
| alpha | Allowed false-positive rate (usually 0.05) |
| Type I error | Saying B wins when it does not (false positive) |
| Type II error | Missing a real win (false negative) |
| Power | Chance of detecting a real effect (aim 80%) |
| Confidence interval | Range of plausible lifts; if it crosses 0 the lift may be zero |
| Lift | Absolute (points) or relative (%) improvement |
| SRM | Sample-ratio mismatch: the split differs from the planned split |
| Novelty effect | New things look good at first, then fade |

## Formulas
- Conversion p = x / n
- Pooled p = (x1 + x2) / (n1 + n2)
- SE = sqrt( p(1-p) (1/n1 + 1/n2) )
- z = (p2 - p1) / SE
- Sample size per group = (1.96 + 0.84)^2 [p1(1-p1) + p2(1-p2)] / (p2 - p1)^2

## CampusSwap result in one line
28.57% -> 58.33% (+29.76 points), z = 1.904, p = 0.057, Fisher p = 0.087, 95% CI -0.58 to +54.85 points, power about 48% -> **Modify / Extend test**.

## Common mistakes
Peeking and stopping early, tiny samples, many metrics without correction, ignoring SRM, shipping several changes at once, forgetting guardrail metrics.
