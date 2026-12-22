# Blinkit Delivery SLA KPI Tree

- **North Star:** `on_time_pct` = **77.9025%** (share of clean orders delivered in `<= 10` minutes; owner: Regional Operations Director).

## Influencing Metrics (Operations Levers)
- **Evening peak order share** (`evening_peak_orders / rows_clean` = `2757 / 8734` = **31.5663%**; owner: Demand & Promotions Lead): shifting or smoothing evening demand reduces queue congestion during the 19:00-22:00 window.
- **Fruits & Vegetables order share** (`fruits_veg_orders / rows_clean` = `1891 / 8734` = **21.6510%**; owner: Dark-Store Merchandising Lead): higher picking complexity in fresh produce slows order prep and pulls `on_time_pct` down.
- **Mean delivery time** (`mean_delivery_min` = **8.7362** minutes; owner: Last-Mile Dispatch Lead): lowering average turnaround shifts the distribution left across the 10-minute SLA boundary.
- **Daily order volume** (`rows_clean / distinct_order_dates` = `8734 / 28` = **311.9286** orders/day; owner: Store Capacity Planning Lead): higher daily load strains rider-to-order ratios and raises queue wait times.

## Guardrails
- **Strict on-time rate** (`on_time_pct_strict` = **65.0905%**; owner: SLA Quality Assurance Lead): pushing deliveries just under 10 minutes can bunch orders right at 10.0 minutes and mask real slack.
- **Median delivery time** (`median_delivery_min` = **9.0000** minutes; owner: Fleet Operations Lead): teams could prioritise easy short orders to lift the 10-minute share while letting typical delivery times drift upward.
- **Blank delivery share** (`blank_delivery_min / rows_after_dedupe` = `266 / 9000` = **2.9556%**; owner: Data Engineering Lead): rushing reporting or dropping slow unrecorded orders can artificially inflate `on_time_pct`.

## Analytical Scope
This KPI tree is descriptive (it summarises what happened and who owns each lever), and Part C adds prescriptive sizing via regression-based minutes saved and cluster residual checks.