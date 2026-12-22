# Blinkit Delivery SLA Diagnostic

Repository front door for the BITSoM Blinkit Delivery SLA Diagnostic decision pack on branch `main`.

## Run Order (from repository root)
1. `python3 generate_data.py`
2. `python3 code/part_a.py`
3. `python3 code/part_b.py`
4. `python3 code/part_c.py`

## Fingerprint (`outputs/fingerprint.txt`)
```text
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
<<<<<<< HEAD
```

## **Cleaning Rationale (One Sentence per Rule)**
=======
'''


## Pinned Cleaning Rationale (One Sentence per Rule)
>>>>>>> ef581f5d6fbc04c3ec49ef1567600e16570c0f95
Duplicates: Dropping exact duplicate rows keeps each order once so repeated exports do not inflate volume or skew averages.

Defect counts: Counting defects after deduplication and before edits records the exact data-quality baseline for auditability.

Text standardisation: Mapping cluster and category variants to canonical labels prevents artificial fragmentation in group-by tables.

Impossible values: Replacing values above 90 minutes or 10 km with valid medians (median_valid_delivery = 9.0000, median_valid_distance = 1.8000, computed on the deduplicated table before any replacement) prevents typing errors from distorting means.

Blank delivery times: Dropping rows with missing delivery_min avoids fabricating outcomes for orders that have no recorded duration.

Derived columns: Adding date, hour, band, SLA indicators, and category/peak flags makes downstream grouping and regression reproducible.

<<<<<<< HEAD
## **AI-Assistance Note**

An AI assistant helped scaffold the Python scripts (code/part_a.py, code/part_b.py, code/part_c.py), format Markdown documentation, and draft initial governance text; all code was executed and all numbers were verified against the committed outputs/ files.
=======
## AI-Assistance Note
An AI assistant helped scaffold the Python scripts (code/part_a.py, code/part_b.py, code/part_c.py), format Markdown documentation, and draft initial governance text; all code was executed and all numbers were verified against the committed outputs/ files.
>>>>>>> ef581f5d6fbc04c3ec49ef1567600e16570c0f95
