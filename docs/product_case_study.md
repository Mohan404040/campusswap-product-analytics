# Case study: fixing the contact-to-sale leak at CampusSwap

**Situation.** CampusSwap is a zero-commission marketplace for verified Dayananda Sagar students (INR 9 per listing, admin approval). In its first weeks, 172 students visited, 120 verified and 60 items were listed, but only 12 sold (7.0% overall).

**Task.** As product analysts, find where the funnel leaks, design an A/B test for a fix and recommend implement / modify / reject.

**Action.**
1. Instrumented 8 events and analysed 887 events with GA4, Mixpanel, Amplitude and PostHog, then reproduced everything in Python.
2. Funnel: the largest drop-off was *seller contacted -> sold* (71.4%, 30 of 42 students). Causes: the "Contact Seller" button opened an external email, nothing could be saved, and supply was single-campus.
3. Strategy: In-App Wishlist, Shortlist Cart and Multi-Campus Federation (DSU, DSATM, DSI), prioritised with RICE.
4. A/B test: primary KPI inquiry-to-sale; supporting metrics sell-through, week-1 retention, days to sell.
5. Statistics: z-test, Fisher exact, Newcombe interval, power and SRM check.

**Result.** Inquiry-to-sale rose from 28.57% to 58.33% (+29.76 points). p = 0.057 and the 95% interval (-0.58 to +54.85 points) narrowly crosses zero; power is about 48% with 12 treatment inquiries and the allocation was 42:12. Supporting metrics all moved the right way (week-1 retention 63.4% -> 77.3%, sell-through 20.0% -> 46.7%, days to sell 8.2 -> 3.4).

**Decision.** MODIFY / EXTEND TEST: keep the features, run a concurrent randomised 50/50 follow-up to about 40 inquiries per group, add in-app chat and a seller-response badge, personalise by campus.

**What I learned.** A big lift on a small sample is a hypothesis, not proof; check power and sample-ratio mismatch before celebrating; segment by device and campus; document data limitations honestly.
