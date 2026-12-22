To: Regional Operations Director, Blinkit
From: Operations Analytics
Date: 2026-12-23
Subject: Where the 10-Minute Promise Breaks and First Three Fixes

The problem is that a single city-wide average hides where Blinkit's 10-minute delivery SLA (`delivery_min <= 10`) fails across Mumbai and Bengaluru. Across 8,734 clean orders over four weeks, overall on-time performance is 77.9025% (strict `< 10` minutes is 65.0905%), yet operations needs to know which shifts, clusters, and levers to fund first.

The challenge starts with data trust and statistical caution. The raw extract had 9,060 rows, including 60 exact duplicates, 266 blank delivery times, 23 impossible delivery times above 90 minutes, 42 impossible distances above 10 km, and inconsistent cluster and category spellings. Even after cleaning, cell rankings suffer from post-hoc selection bias, and observational regression cannot prove causation; where unmeasured factors drive delays, cause unknown.

Our resolution ranks fixes by operational urgency and feasibility, not raw minutes alone. Start with `evening_peak_capacity` (estimated 7,017.7456 minutes saved across 2,757 evening orders) to attack Andheri | Evening (8.2627% on time) and Koramangala | Evening (30.5785%). Next, pursue `shorter_radius_0_5km` (9,028.5037 minutes saved across 8,734 orders), then `fruits_veg_picking` (2,960.5123 minutes saved across 1,891 orders). Note that rider-to-order ratios are collinear with evening peak (r = -0.9607) and were excluded from the final model (`R2 = 0.6790`).

The main caveat that could flip this order is fixed capital cost and store-lease constraints for radius reduction (assumed at INR 0 here until finance prices store expansion). Next step: launch a cluster-randomised A/B test of evening rider capacity in Andheri and Koramangala, owned by the Regional Operations Director, starting 2027-01-06.