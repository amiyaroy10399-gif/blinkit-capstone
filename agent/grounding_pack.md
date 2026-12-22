# Grounding Pack — Blinkit SLA Diagnostic

## Grounding Data (Sourced from Committed Outputs)
1. `raw_rows = 9060`, `duplicate_rows = 60`, `rows_after_dedupe = 9000` (`outputs/part_a_results.txt`).
2. `rows_clean = 8734` (`orders_mumbai = 4349`, `orders_bengaluru = 4385`) across `distinct_order_dates = 28` (`outputs/part_a_results.txt`).
3. `on_time_pct = 77.9025`, `on_time_pct_strict = 65.0905`, `mean_delivery_min = 8.7362`, `median_delivery_min = 9.0000` (`outputs/part_a_results.txt`).
4. `bottleneck_1 = Andheri | Evening` (`8.2627%`), `bottleneck_2 = Koramangala | Evening` (`30.5785%`), `bottleneck_3 = Whitefield | Lunch` (`51.4986%`); `fourth_lowest_cell = Powai | Evening` (`70.1717%`) (`outputs/part_b_results.txt`).
5. `test1_p_one_tail = 0.0000`, `test1_reject_h0 = yes` (`mean_a = 8.1374`, `mean_b = 12.0907`) (`outputs/part_b_results.txt`).
6. `test2_p_one_tail = 0.2697`, `test2_reject_h0 = no` (`mean_a = 8.2602`, `mean_b = 8.3104`) (`outputs/part_b_results.txt`).
7. `corr_riders_evening_peak = -0.9607`; final OLS `model_r2 = 0.6790`, `coef_evening_peak = 2.5454`, `coef_distance_km = 2.0674`, `coef_fruits_veg = 1.5656` (`outputs/part_c_results.txt`).
8. Fix minutes saved: `shorter_radius_0_5km = 9028.5037`, `evening_peak_capacity = 7017.7456`, `fruits_veg_picking = 2960.5123` (`outputs/part_c_results.txt`).
9. `clusters_flagged_residual_gt_0_5 = Andheri`, `top_residual_cluster_mean = 0.9345` (`outputs/part_c_results.txt`).

## Decision Guidelines
1. Read `fix_rank_1` minutes saved alongside operational feasibility and SLA concentration before funding capital-heavy radius cuts first.
2. Treat a difference as statistically supported only when the pre-specified test rejects H0 at `alpha = 0.05`, while noting post-hoc selection bias on bottleneck cells.
3. Never recommend a fix on a single metric alone; check guardrails (`on_time_pct_strict`, `median_delivery_min`, blank share) and cluster residuals.
4. Exclude collinear demand ratios (`riders_per_open_order`) when they duplicate an indicator (`evening_peak`) and flip coefficient signs.