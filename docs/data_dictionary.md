# Data Dictionary — `data/orders_raw.csv`

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Unique order identifier | Integer ID (1-9000 in generator) | Order Platform Engineering | Duplicate rows planted: 60 exact duplicate rows removed before cleaning (raw_rows = 9060, rows_after_dedupe = 9000). |
| orders_raw | store_id | Dark store serving the order | Integer store ID (1-12) | Store Network Operations | Store-to-cluster mapping drift risk if store IDs are reassigned without updating lookup tables. |
| orders_raw | cluster | Dark-store cluster name | Text (6 canonical clusters) | Regional Operations | Inconsistent spellings planted: 17 distinct raw spellings before standardisation (reduced to 6 clusters). |
| orders_raw | city | Operating city | Mumbai, Bengaluru | Regional Operations | City-cluster mismatch risk if manual overrides mislabel a store's city. |
| orders_raw | category | Product category of the order | Text (5 canonical categories) | Category Merchandising | Inconsistent spellings planted: 10 distinct raw spellings before standardisation (reduced to 5 categories). |
| orders_raw | order_ts | Order placement timestamp | Timestamp (`YYYY-MM-DD HH:MM:SS`) | Order Platform Engineering | Timezone or clock-skew risk across 28 days (2026-10-05 to 2026-11-01) affecting hour-band assignment. |
| orders_raw | items | Count of items in the order | Integer (>= 1) | Checkout & Cart Team | Extreme basket sizes or zero/negative values could skew picking-time estimates. |
| orders_raw | distance_km | Straight-line/routed distance | Kilometres (float) | Geo & Routing Team | Impossible values planted: 42 rows with distance_km > 10 (wrong unit), replaced with median_valid_distance = 1.8000. |
| orders_raw | riders_per_open_order | Riders online per open order | Ratio (float) | Dispatch & Fleet Ops | Strong collinearity with evening_peak (r = -0.9607), causing unstable regression signs if kept together. |
| orders_raw | delivery_min | Order-to-delivery duration | Minutes (numeric) | Last-Mile Telemetry | Blanks planted: 266 missing values (dropped); impossible values planted: 23 rows with delivery_min > 90, replaced with median_valid_delivery = 9.0000. |