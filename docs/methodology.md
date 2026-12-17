# Methodology

## 1. Instrumentation and tools
Eight events were tracked in the CampusSwap web app and exported to CSV. The same file was loaded into **Mixpanel** (funnels), **Amplitude** (cohort retention) and **PostHog** (journeys, session replay, feature flags); **Google Analytics 4** provided traffic and location. This repository re-computes everything in Python so every number is reproducible.

## 2. Funnel analysis
Unique users per step (`src/campusswap/funnel.py`). The largest drop-off is the step with the highest drop-off percentage.

## 3. Retention and churn
Cohorts are weekly signup groups. Week 0 starts at each user's first event; a user is retained in week w if they start a session in that week (`src/campusswap/retention.py`).

## 4. North Star Metric
**Weekly completed campus swaps.** Drivers: active listings, saves per buyer, contact-to-sale rate, multi-campus reach. Supporting: verified signups, week-1 retention, days to sell.

## 5. A/B test
- **Unit:** a seller inquiry. **Outcome:** item marked sold.
- **H0:** p_B = p_A. **H1:** p_B > p_A.
- **Tests:** pooled two-proportion z-test, Fisher exact test (small counts), Newcombe hybrid-score interval for the lift, Wilson intervals per group.
- **Power:** n per group = (z_a/2 + z_b)^2 [p1(1-p1) + p2(1-p2)] / (p2 - p1)^2.
- **Validity checks:** sample-ratio mismatch (binomial test), novelty effect, bundled features, historical control.
- **Decision rule:** p < 0.05 and power >= 80% -> SCALE; 0.05 <= p <= 0.10 -> MODIFY / EXTEND; p > 0.20 -> KILL.

## 6. Segmentation and personalisation
Segments: campus (DSU / DSATM / DSI), device (mobile / desktop), category behaviour, big-ticket sellers. Strategies: (1) cross-campus syllabus recommendation (KNN on department x semester), (2) price-drop and urgency nudges for wishlist / cart savers. No model has been trained yet; 142 students are too few.

## 7. Ethics
Pseudonymous ids, DSU-family email verification only, data minimisation (8 event types), segment-wise reporting to avoid bias towards the large DSU campus, and a randomised allocation for the follow-up test.

## 8. Data notes
- The A2 numbers come from a real export. The A3 treatment numbers come from the A3 admin dashboard, whose experiment counters were seeded for the coursework demonstration, so treat the treatment effect as illustrative.
- The Amplitude dashboard shows overall week-1 / week-2 retention of 63.4% / 49.4% (it includes the 4-student Cohort 5); recomputing from the CSV gives a user-weighted 63.8% / 50.0%. Weeks 3 and 4 match (37.5%, 30.0%).
- The dashboard's live A3 counters (e.g. 30 students, 39 listings) keep growing with real use; the analysis here freezes the experiment base (22 students, 15 listings, 7 sales).
- The treatment group has 12 inquiries against 42 for control, so the split is not 50/50 (sample-ratio-mismatch p < 0.001) and the control is a historical group.
