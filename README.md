# Blinkit Delivery SLA Diagnostic

BITSoM Business Analytics decision pack on branch `main` examining where Blinkit's 10-minute delivery promise (`delivery_min <= 10`) breaks across Mumbai and Bengaluru using synthetic order data.

## Questions Addressed

1. **Trustworthiness:** Can the raw order extract be trusted after duplicates, blanks, typing errors, and spelling variants, and which KPIs and owners govern it?
2. **Bottlenecks:** Where does on-time performance break (cluster, hour band, category, or cell), and are the differences real in a four-week sample?
3. **Priorities & Limits:** Which three fixes should operations fund first by minutes saved and feasibility, and what can the regression model not explain?

## Run Order (from repository root)
1. `python3 generate_data.py`
2. `python3 code/part_a.py`
3. `python3 code/part_b.py`
4. `python3 code/part_c.py`

## Fingerprint (`outputs/fingerprint.txt`)

orders_raw.csv rows = 9060

sum of items = 37016

sum of store_id = 59229


## Pinned Cleaning Rationale (One Sentence per Rule) 

Duplicates: Dropping exact duplicate rows keeps each order once so repeated exports do not inflate volume or skew averages.

Defect counts: Counting defects after deduplication and before edits records the exact data-quality baseline for auditability.

Text standardisation: Mapping cluster and category variants to canonical labels prevents artificial fragmentation in group-by tables.

Impossible values: Replacing values above 90 minutes or 10 km with valid medians (median_valid_delivery = 9.0000, median_valid_distance = 1.8000, computed on the deduplicated table before any replacement) prevents typing errors from distorting means.

Blank delivery times: Dropping rows with missing delivery_min avoids fabricating outcomes for orders that have no recorded duration.

Derived columns: Adding date, hour, band, SLA indicators, and category/peak flags makes downstream grouping and regression reproducible.


## Files in Repository

Root: README.md, requirements.txt, generate_data.py, helpers.py, .gitignore

Code (code/): part_a.py (cleaning & KPIs), part_b.py (tables & Welch tests), part_c.py (OLS regression, fix sizing & residuals)

Outputs (outputs/): fingerprint.txt, part_a_results.txt, part_b_results.txt, part_c_results.txt, part_b_cell_table.csv, part_b_band_table.csv, part_b_category_table.csv, part_b_cluster_table.csv, part_c_regression.csv, part_c_residual_by_cluster.csv

Docs (docs/): kpi_tree.md, data_dictionary.md, part_b_findings.md, part_c_findings.md, chart_spec.md, executive_memo.md

Agent (agent/): agent_spec.md, grounding_pack.md, baseline_run.md, run_1.md, verification_log.md


## AI-Assistance Note 
An AI assistant helped scaffold code/part_a.py, code/part_b.py, and code/part_c.py, format Markdown docs, and draft initial agent/ governance text; all scripts were executed from the repository root and all reported figures were checked against the committed outputs/ files.
