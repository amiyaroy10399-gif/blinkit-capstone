# Chart Specification — Blinkit Delivery SLA Decision Pack

## Chart 1: Bottleneck Cell On-Time Rate (Top 4 Lowest Cells)
- **Question:** Which cluster-by-band cells fail the 10-minute SLA most severely?
- **Type & rule:** Horizontal bar chart (comparison rule).
- **Axes & units:** X-axis: `on_time_pct` (%, 0 to 100); Y-axis: `cell` (cluster | band).
- **Baseline:** Zero baseline (`0%`) so differences in SLA compliance are not exaggerated (lie factor = 1.0).
- **Colour:** Colour-blind-friendly sequential/highlight palette (Okabe-Ito inspired): high-risk coral/red-orange for cells below 60% (`Andheri | Evening`, `Koramangala | Evening`, `Whitefield | Lunch`), muted slate for `Powai | Evening`.
- **Table of values** (from `outputs/part_b_cell_table.csv` and `outputs/part_b_results.txt`):
  | cell | orders | on_time_pct | mean_delivery_min |
  |---|---:|---:|---:|
  | Andheri | Evening | 472 | 8.2627 | 13.6377 |
  | Koramangala | Evening | 484 | 30.5785 | 11.8079 |
  | Whitefield | Lunch | 367 | 51.4986 | 10.4741 |
  | Powai | Evening | 466 | 70.1717 | 9.4871 |

## Chart 2: Candidate Fixes — Estimated Minutes Saved (4 Weeks)
- **Question:** How many total minutes does each candidate operational fix save?
- **Type & rule:** Vertical bar chart (comparison rule).
- **Axes & units:** X-axis: candidate fix; Y-axis: estimated minutes saved (minutes, 0 to 10000).
- **Baseline:** Zero baseline (`0` minutes) to preserve proportional bar heights.
- **Colour:** Ordered saturation in blue-teal (no rainbow): darkest tone for `shorter_radius_0_5km`, medium for `evening_peak_capacity`, lighter for `fruits_veg_picking`.
- **Table of values** (from `outputs/part_c_results.txt`):
  | fix | minutes_saved |
  |---|---:|
  | shorter_radius_0_5km | 9028.5037 |
  | evening_peak_capacity | 7017.7456 |
  | fruits_veg_picking | 2960.5123 |

## Chart 3: Mean Regression Residual by Cluster
- **Question:** Which clusters remain slower than the regression model predicts?
- **Type & rule:** Diverging bar chart around zero (relationship/residual diagnostic rule).
- **Axes & units:** X-axis: cluster; Y-axis: mean residual `delivery_min - prediction` (minutes).
- **Baseline:** Zero baseline (`0.0` minutes) with a reference threshold line at `+0.5` minutes.
- **Colour:** Diverging colour-blind-safe palette: amber/vermilion for flagged `Andheri` (`> +0.5`), muted grey-blue for remaining clusters.
- **Table of values** (from `outputs/part_c_residual_by_cluster.csv`):
  | cluster | residual |
  |---|---:|
  | Andheri | 0.9345 |
  | Koramangala | 0.3145 |
  | Whitefield | 0.1895 |
  | Powai | -0.4657 |
  | HSR Layout | -0.4916 |
  | Thane | -0.4986 |

## Dashboard Layout
On a single tiled dashboard, Chart 1 sits top-left, Chart 2 sits top-right, and Chart 3 spans the bottom row. Chart 1 acts as the primary cross-filter (clicking a cluster-band cell filters Chart 3 to that cluster where applicable), and readers get a single global `city` / `band` filter (All, Mumbai, Bengaluru; All bands) plus a reset control.