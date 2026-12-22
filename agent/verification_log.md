# Verification Log — Guided Run 1

| Claim from run_1.md | Checked file & value | Verdict |
|---|---|---|
| 8,734 clean orders; Mumbai 4,349; Bengaluru 4,385 | `outputs/part_a_results.txt`: `rows_clean = 8734`, `orders_mumbai = 4349`, `orders_bengaluru = 4385` | supported |
| Overall on-time 77.9025%; strict 65.0905% | `outputs/part_a_results.txt`: `on_time_pct = 77.9025`, `on_time_pct_strict = 65.0905` | supported |
| Bottlenecks: Andheri | Evening 8.2627%, Koramangala | Evening 30.5785%, Whitefield | Lunch 51.4986% | `outputs/part_b_results.txt`: matches all three keys and values | supported |
| Test 1 p = 0.0000; Andheri residual 0.9345 | `outputs/part_b_results.txt` (`test1_p_one_tail = 0.0000`), `outputs/part_c_results.txt` (`top_residual_cluster_mean = 0.9345`) | supported |
| Fix minutes saved: shorter_radius_0_5km 9028.5037, evening_peak_capacity 7017.7456, fruits_veg_picking 2960.5123 | `outputs/part_c_results.txt`: matches all three keys | supported |

## Defects Found Across Both Runs
1. **Unverified generic operational claims (baseline run):** The baseline reply stated generic causes (traffic corridors, SKU pre-staging) without any grounded metrics, creating hallucination risk if quoted in a memo.
2. **Missing guardrail & cost caveat in guided reply:** Although the guided reply ordered the three fixes sensibly, it omitted the blank-delivery guardrail (`266 / 9000`) and INR capital-cost caveat needed before funding `shorter_radius_0_5km`.

## Baseline vs. Guided Comparison
The grounding pack replaced generic speculation with exact committed metrics, bottleneck cell names, and the feasibility-adjusted fix order. It did not eliminate the need for human verification of omitted guardrails and cost assumptions. It also could not turn observational regression findings into causal proof without a live experiment.