# Interview prep for this project

## 30-second pitch
"CampusSwap is a student resale marketplace my team built and analysed. Using funnel analysis on 887 events we found that 71% of students who contacted a seller never bought. We designed an A/B test with a wishlist and shortlist cart: conversion went from 28.6% to 58.3%, but with only 12 treatment inquiries the p-value was 0.057 and power about 48%, so I recommended extending the test with a proper 50/50 split instead of rolling out blindly."

## Product questions
**Why a North Star Metric?** One number that moves only when students get value: weekly completed campus swaps.
**What is your primary KPI?** Inquiry-to-sale conversion (sales / seller inquiries). Guardrails: listing-fee revenue, verification rate.
**Where was the biggest drop-off?** Seller contacted -> sold, 71.4% (30 of 42).
**Why did it happen?** Contact opened an external email (slow replies), no saved items, single-campus supply.
**What did you build to fix it?** In-app Wishlist, Shortlist Cart and multi-campus accounts.
**How did you prioritise?** RICE: Wishlist about 96, Shortlist Cart about 84, campus filter about 70, in-app chat about 55, email digest about 40.

## Analytics questions
**Funnel vs cohort?** Funnel = steps in one journey; cohort = groups by signup week followed over time.
**Retention vs churn?** Churn = 100 - retention; week-1 churn was about 36%.
**Why Mixpanel, Amplitude, PostHog, GA4?** GA4 traffic/geo, Mixpanel funnels, Amplitude retention, PostHog replay + flags + experiments.
**Which segment converts best?** Mobile: 11 of 29 contacts sold (37.9%) vs 1 of 13 on desktop (7.7%).

## Statistics questions
**Why a z-test and Fisher?** Z-test for large samples; Fisher is exact and safer with 12 treatment inquiries. Both give p about 0.06-0.09.
**Is the result significant?** At alpha 0.05 no (p = 0.057); at 0.10 yes. The CI (-0.58 to +54.85) just crosses zero.
**What is power?** Chance to detect a real effect; ours is about 48%, target 80%. About 40 inquiries per group are needed.
**What is SRM?** The split (42 vs 12) differs from 50/50 (p < 0.001), so randomisation is questionable; control is a historical group.
**Why not just ship it?** Small samples exaggerate effects (winner's curse); the true lift may be near +16 points, which needs about 131 per group.
**One-sided or two-sided?** H1 is directional (B > A), giving p = 0.028; the stricter two-sided p = 0.057 is the safer report.

## Hard questions (answer honestly)
**Was the treatment data real?** The baseline is a real export; the treatment counters were seeded for the assignment, so the effect is illustrative.
**What would you do differently?** Randomise concurrently, pre-register the sample size, log wishlist/cart events, test one change at a time.
**What did you learn?** Check power and SRM first; report intervals, not only p-values; segment results.

## Engineering questions
**How is the repo organised?** `src/campusswap` (funnel, retention, abtest, segments, plots), `scripts/run_analysis.py`, tests, notebooks, docs, CI.
**How do you know the numbers are right?** 12 unit tests pin every figure in the report; CI runs them on each push.
