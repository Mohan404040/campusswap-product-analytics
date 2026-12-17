# Data dictionary

## `data/raw/campusswap_events.csv`
| Column | Type | Meaning |
|---|---|---|
| `distinct_id` | string | Pseudonymous user id (`u001`-`u172`) |
| `event` | string | One of the 8 events below |
| `timestamp` | ISO-8601 | Event time with +05:30 offset (IST) |
| `time` | int | Unix time in seconds |
| `cohort` | string | Weekly signup cohort, `Cohort 1` to `Cohort 5` |
| `platform` | string | `mobile_web` or `desktop_web` |
| `category` | string | Item category (listing / sale events only) |
| `item_id` | string | Item identifier (listing / sale events only) |
| `price_inr` | float | Item price in INR (listing / sale events only) |
| `listing_fee_inr` | float | Listing fee, INR 9 per approved listing |

## Events
| Event | Fired when | Funnel step |
|---|---|---|
| `home_page_viewed` | Student opens the home page | 1 |
| `login_page_viewed` | Student opens login / register | 2 |
| `dsu_email_verified` | DSU email verified | 3 |
| `session_started` | A session starts (used for retention) | - |
| `listings_browsed` | Marketplace listings browsed | 4 |
| `item_listed` | Student lists an item (INR 9 fee) | 5 |
| `seller_contacted` | Buyer contacts a seller | 6 |
| `item_sold` | Item marked sold | 7 |

## Metric definitions
- **Step conversion** = users at step / users at previous step x 100
- **Drop-off** = 100 - step conversion
- **Overall conversion** = users at step / users at step 1 x 100
- **Retention (week w)** = cohort users with a session in week w after their first visit / cohort size x 100
- **Churn** = 100 - retention
- **Inquiry-to-sale conversion** (primary KPI) = sales / seller inquiries
- **Sell-through** = items sold / approved listings
- **GMV** = sum of sale prices
