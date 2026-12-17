# CampusSwap Product Analytics

<div align="center">

<a href="https://github.com/Mohan404040"><img src="https://github.com/Mohan404040.png?size=110" width="92" alt="Mohan V S GitHub profile avatar" /></a>

**Mohan V S** · AI & Robotics · Dayananda Sagar University

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Inter&size=19&duration=3400&pause=1000&color=2F81F7&center=true&vCenter=true&width=730&lines=CampusSwap;Marketplace%20Analytics%20and%20A%2FB%20Testing)](https://git.io/typing-svg)

[GitHub](https://github.com/Mohan404040) · [LinkedIn](https://www.linkedin.com/in/mohan077/) · [Portfolio](https://mohan-v-s-aiml-portfolio.lovable.app/)

</div>

---

[![CI](https://github.com/Mohan404040/campusswap-product-analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/Mohan404040/campusswap-product-analytics/actions)
![Python](https://img.shields.io/badge/python-3.10%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green)

**Funnel, cohort-retention and A/B-testing analysis of CampusSwap**, a zero-commission resale marketplace for verified students of Dayananda Sagar University (DSU, DSATM, DSI). The project finds *where* students drop off, tests *a fix* and recommends *what to ship*, using GA4, Mixpanel, Amplitude, PostHog and a reproducible Python toolkit.

> Course project (Product Analytics, 23OE0022) by Team 04. Apps built with Lovable: [Assignment 2 baseline](https://dsu-campus-swap.lovable.app/) and [Assignment 3 improved app](https://ds-campus-swap.lovable.app/). Admin pages require authorized login.

[![Live Demo](https://img.shields.io/badge/Live-CampusSwap-0A66C2)](https://ds-campus-swap.lovable.app/) [![Python](https://img.shields.io/badge/Python-Analytics-3776AB?logo=python&logoColor=white)](scripts/) [![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## Live application

[![Live Demo](https://img.shields.io/badge/Live_Demo-CampusSwap-blue)](https://ds-campus-swap.lovable.app/)

**[Open CampusSwap — Live App](https://ds-campus-swap.lovable.app/)**

CampusSwap is a student marketplace built with Lovable, React, TypeScript and Supabase. It supports verified student access, product listings, browsing, seller contact, wishlist and shortlist cart. This repository contains the accompanying product analytics implementation, rather than the full deployed application's source code.

## TL;DR

| Question | Answer |
|---|---|
| Data | 887 events, 172 users, 8 event types (28 Sep - 4 Nov 2026) |
| Biggest problem | **71.4% leak** between *seller contacted* and *item sold* (30 of 42 students) |
| Overall funnel | 172 visitors -> 120 verified -> 60 listings -> 42 contacts -> **12 sold (7.0%)** |
| Fix tested | In-App **Wishlist** + **Shortlist Cart** + **Multi-Campus** federation |
| A/B result | Inquiry-to-sale **28.57% -> 58.33% (+29.76 pts, +104% relative)** |
| Statistics | z = 1.904, p = 0.057 (two-sided), Fisher p = 0.087, 95% CI of lift -0.58 to +54.85 pts |
| Power | about 48% now; about 40 inquiries per group needed for 80% |
| Verdict | **MODIFY / EXTEND TEST** (promising, not yet conclusive) |

![Funnel](outputs/figures/02_funnel_a2_vs_a3.png)

## What is inside
- **Funnel analysis** - conversion and drop-off per step, by device
- **Cohort retention and churn** - weekly cohorts (baseline vs improved)
- **A/B test statistics** - z-test, Fisher exact, Wilson and Newcombe intervals, power / sample size, sample-ratio mismatch
- **Segments and personalisation** - campus, device, category; two personalisation strategies
- **North Star Metric** - weekly completed campus swaps
- **Reproducible code, tests, notebooks, CI and reports**

| Retention | A/B result |
|---|---|
| ![Retention](outputs/figures/04_retention_heatmap.png) | ![A/B](outputs/figures/08_ab_conversion_ci.png) |
| ![Platform](outputs/figures/06_funnel_by_platform.png) | ![Power](outputs/figures/09_ztest_and_power.png) |

## Key findings
1. **Verification is not the problem** - 99.2% of login visitors verify; 29.7% never reach the login page.
2. **Closing the deal is** - only 12 of 42 contacted sellers end in a sale. The contact button opened an external email, nothing could be saved, and supply was single-campus.
3. **Mobile wins** - mobile is 60.5% of users and closes 37.9% of contacts versus 7.7% on desktop.
4. **Cheap, everyday items sell** - hostel essentials (4 of 8 listings) and sports (3 of 7); cycles (0 of 9) and electronics (1 of 5) stall. GMV INR 5,980, median sale INR 325.
5. **Churn is steepest in week 1** (about 36%); week-1 retention improves from 60.0% to 67.9% across baseline cohorts and is 75-80% for the improved cohorts.
6. **The A/B lift is large but under-powered** - 12 treatment inquiries, a 42:12 split (sample-ratio mismatch, p < 0.001) and a historical control, so the recommendation is to extend with a concurrent randomised 50/50 test.

## Data and honesty note
- `data/raw/campusswap_events.csv` is a **real event export** from the baseline app (pseudonymous user ids only).
- The **treatment (Assignment 3) numbers come from the improved app's admin dashboard, whose experiment counters were seeded for the coursework demo**. Treat the treatment effect as illustrative, not as production evidence.
- See [`docs/methodology.md`](docs/methodology.md) for data notes and known differences between dashboard and recomputed numbers.

## Quick start
```bash
git clone https://github.com/Mohan404040/campusswap-product-analytics.git
cd campusswap-product-analytics
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python scripts/run_analysis.py      # tables -> outputs/tables, charts -> outputs/figures, numbers -> outputs/results.json
pytest -q                           # 12 tests pin every number in the report
jupyter notebook notebooks/         # explore step by step
```

## Repository structure
```
campusswap-product-analytics/
|-- data/            raw event export + processed A/B, funnel and economics tables
|-- src/campusswap/  data, funnel, retention, abtest, segments, plots
|-- scripts/         run_analysis.py (one command, whole analysis)
|-- notebooks/       01 funnel & retention, 02 A/B test (executed)
|-- tests/           pytest suite for stats, funnel and retention
|-- outputs/         generated figures, tables and results.json
|-- reports/         course reports (A2, A3, final)
|-- docs/            methodology, A/B guide, data dictionary, case study, interview prep, resume bullets
`-- .github/         CI workflow
```

## Method in brief
| Step | Tool in repo |
|---|---|
| Funnel | `funnel.funnel_table`, `funnel.funnel_by` |
| Retention / churn | `retention.weekly_retention`, `retention.churn_from_retention` |
| A/B statistics | `abtest.summarize` (z, Fisher, Newcombe, power, SRM) |
| Segments | `segments.contact_to_sale_by_platform`, `segments.category_summary` |
| Charts | `plots.*` (A2 green, A3 orange) |

## Limitations and next steps
- Small treatment sample (12 inquiries, 22 students) and three features released together.
- Add in-app chat and a seller-response badge; train the cross-campus recommender (KNN on department x semester) once more students join.
- Re-run the experiment with a concurrent 50/50 split and report results by campus and device.

## Documentation
[Methodology](docs/methodology.md) | [A/B testing guide](docs/ab_testing_guide.md) | [Data dictionary](docs/data_dictionary.md) | [Case study](docs/product_case_study.md) | [Interview prep](docs/interview_prep.md) | [Resume bullets](docs/resume_bullets.md)

## Team and license
**[Mohan V S](https://github.com/Mohan404040)** — project team member, AI & Robotics, Dayananda Sagar University. This is collaborative Team 04 coursework.

Collaborative coursework by Team 04, School of Engineering, Dayananda Sagar University. Released under the [MIT License](LICENSE).
