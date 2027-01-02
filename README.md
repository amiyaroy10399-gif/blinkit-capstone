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

Root files

README.md: Front door documenting the run order from the repository root, reference fingerprint lines, cleaning rationale, and AI-assistance note.

requirements.txt: Pins the Python dependencies (pandas, numpy, scipy).

.gitignore: Keeps local/generated artifacts out of Git (notably data/, caches, and virtual environments, unless you explicitly choose to track data/orders_raw.csv).

generate_data.py: Verbatim synthetic data generator that creates data/orders_raw.csv (9,060 rows).

helpers.py: Shared CSV loading, deduplication, formatting, Welch test, and OLS reporting helpers imported by the scripts.

code/ (Reproducible Pipeline)

part_a.py: Computes the dataset fingerprint, applies the pinned cleaning rules in order, derives SLA/time columns, and exposes clean_part_a() for reuse.

part_b.py: Builds the on_time_pct-sorted group tables and runs the two one-tailed Welch tests.

part_c.py: Checks multicollinearity, fits the full and final OLS models, sizes and ranks the three candidate fixes, and computes cluster residuals.

outputs/ (Generated Text & CSV Artifacts)

fingerprint.txt: Records the three raw-data verification lines (orders_raw.csv rows, sum of items, sum of store_id).

part_a_results.txt, part_b_results.txt, part_c_results.txt: Key-value summaries formatted with fmt().

part_b_*_table.csv: Bottleneck breakdowns by cell (orders >= 150), band, category, and cluster.

part_c_regression.csv and part_c_residual_by_cluster.csv: Final OLS coefficient table and mean residuals by cluster.

docs/ (Analytical & Executive Narratives)

kpi_tree.md and data_dictionary.md: Part A KPI hierarchy (owners, levers, guardrails) and 10-column raw schema with planted defect counts.

part_b_findings.md and part_c_findings.md: Written interpretations, hypothesis-test caveats, fix prioritisation, and A/B test design.

chart_spec.md and executive_memo.md: Specifications and backing tables for three zero-baseline charts, dashboard layout, and a concise director memo.

agent/ (Governance, Runs & Audit Trail)

agent_spec.md and grounding_pack.md: Assistant role, autonomy level, PII/causal guardrails, sourced metrics, and decision rules.

baseline_run.md and run_1.md: Verbatim unguided and guided browser-chat transcripts.

verification_log.md: Fact-check verdicts against outputs/, recorded defects, and the baseline-versus-guided comparison.


## AI-Assistance Note 
An AI assistant helped scaffold code/part_a.py, code/part_b.py, and code/part_c.py, format Markdown docs, and draft initial agent/ governance text; all scripts were executed from the repository root and all reported figures were checked against the committed outputs/ files.
