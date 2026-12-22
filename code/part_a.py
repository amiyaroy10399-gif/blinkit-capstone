import sys
sys.path.insert(0, ".")

from pathlib import Path
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

CLUSTER_MAP = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout",
}


def make_fingerprint():
    """Count the rows and add up the columns named in the brief."""
    df = load_csv("data/orders_raw.csv")
    return [
        f"orders_raw.csv rows = {int(len(df))}",
        f"sum of items = {int(df['items'].sum())}",
        f"sum of store_id = {int(df['store_id'].sum())}",
    ]


def _standardise_cluster(value):
    if pd.isna(value):
        return value
    key = str(value).strip().lower()
    return CLUSTER_MAP.get(key, str(value).strip())


def _standardise_category(value):
    if pd.isna(value):
        return value
    cleaned = str(value).strip().lower().replace(" and ", " & ")
    return cleaned.title()


def _extract_hour(order_ts):
    return int(str(order_ts)[11:13])


def _map_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    return "Evening"


def clean_part_a(raw_path="data/orders_raw.csv"):
    """Apply pinned Part A cleaning rules and return (clean_df, results_dict)."""
    raw = load_csv(raw_path)
    raw_rows = int(len(raw))

    # 1. Drop exact duplicates, keeping first occurrence and row order
    dedup = drop_exact_duplicates(raw).copy()
    rows_after_dedupe = int(len(dedup))
    duplicate_rows = raw_rows - rows_after_dedupe

    # 2. Count defects after deduplication and before replacements
    blank_delivery_min = int(dedup["delivery_min"].isna().sum())
    impossible_delivery = int((dedup["delivery_min"] > 90).sum())
    impossible_distance = int((dedup["distance_km"] > 10).sum())
    distinct_cluster_spellings_before = count_distinct(dedup["cluster"])
    distinct_category_spellings_before = count_distinct(dedup["category"])

    # 3. Standardise cluster and category spellings
    dedup["cluster"] = dedup["cluster"].map(_standardise_cluster)
    dedup["category"] = dedup["category"].map(_standardise_category)
    distinct_cluster_after = count_distinct(dedup["cluster"])
    distinct_category_after = count_distinct(dedup["category"])

    # 4. Compute valid medians before replacing impossible values
    valid_delivery = dedup.loc[
        dedup["delivery_min"].notna() & (dedup["delivery_min"] <= 90), "delivery_min"
    ]
    valid_distance = dedup.loc[
        dedup["distance_km"].notna() & (dedup["distance_km"] <= 10), "distance_km"
    ]
    median_valid_delivery = float(valid_delivery.median())
    median_valid_distance = float(valid_distance.median())

    dedup.loc[dedup["delivery_min"] > 90, "delivery_min"] = median_valid_delivery
    dedup.loc[dedup["distance_km"] > 10, "distance_km"] = median_valid_distance

    # 5. Drop rows with blank delivery_min
    clean = dedup.dropna(subset=["delivery_min"]).copy()

    # 6. Derived columns
    clean["order_date"] = pd.to_datetime(clean["order_ts"]).dt.normalize()
    clean["order_hour"] = clean["order_ts"].map(_extract_hour)
    clean["band"] = clean["order_hour"].map(_map_band)
    clean["on_time"] = (clean["delivery_min"] <= 10).astype(int)
    clean["on_time_strict"] = (clean["delivery_min"] < 10).astype(int)
    clean["fruits_veg"] = (clean["category"] == "Fruits & Vegetables").astype(int)
    clean["evening_peak"] = (clean["band"] == "Evening").astype(int)

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": int(len(clean)),
        "distinct_order_dates": count_distinct(clean["order_date"]),
        "orders_mumbai": int((clean["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((clean["city"] == "Bengaluru").sum()),
        "on_time_pct": float(clean["on_time"].mean() * 100),
        "on_time_pct_strict": float(clean["on_time_strict"].mean() * 100),
        "mean_delivery_min": float(clean["delivery_min"].mean()),
        "median_delivery_min": float(clean["delivery_min"].median()),
        "fruits_veg_orders": int(clean["fruits_veg"].sum()),
        "evening_peak_orders": int(clean["evening_peak"].sum()),
    }
    return clean, results


if __name__ == "__main__":
    out_dir = Path("outputs")
    out_dir.mkdir(parents=True, exist_ok=True)

    fingerprint_lines = make_fingerprint()
    (out_dir / "fingerprint.txt").write_text(
        "\n".join(fingerprint_lines) + "\n", encoding="utf-8"
    )

    _, results = clean_part_a("data/orders_raw.csv")
    result_lines = [f"{key} = {fmt(value)}" for key, value in results.items()]
    (out_dir / "part_a_results.txt").write_text(
        "\n".join(result_lines) + "\n", encoding="utf-8"
    )