import sys
sys.path.insert(0, ".")

from pathlib import Path
import pandas as pd
from helpers import fmt, welch_test
from part_a import clean_part_a


def build_group_table(df, key):
    """Aggregate orders, on_time_pct, and mean_delivery_min by one key, worst first."""
    orders = df.groupby(key)["order_id"].count()
    on_time_pct = df.groupby(key)["on_time"].mean() * 100
    mean_delivery_min = df.groupby(key)["delivery_min"].mean()
    return pd.DataFrame({
        "orders": orders,
        "on_time_pct": on_time_pct,
        "mean_delivery_min": mean_delivery_min,
    }).sort_values(by="on_time_pct", ascending=True)


def run_part_b(raw_path="data/orders_raw.csv", out_dir="outputs"):
    clean, _ = clean_part_a(raw_path)
    clean["cell"] = clean["cluster"] + " | " + clean["band"]

    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    # B.1 Group tables (sorted by on_time_pct ascending)
    cell_all = build_group_table(clean, "cell")
    cell_table = cell_all[cell_all["orders"] >= 150].copy()
    cell_table.to_csv(out_path / "part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    band_table = build_group_table(clean, "band")
    band_table.to_csv(out_path / "part_b_band_table.csv", index_label="band", float_format="%.4f")

    category_table = build_group_table(clean, "category")
    category_table.to_csv(out_path / "part_b_category_table.csv", index_label="category", float_format="%.4f")

    cluster_table = build_group_table(clean, "cluster")
    cluster_table.to_csv(out_path / "part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    bottlenecks = list(cell_table.index[:3])
    fourth_lowest_cell = cell_table.index[3]
    bottleneck_orders = int(clean["cell"].isin(bottlenecks).sum())

    # B.2 Welch one-tailed tests (alpha = 0.05)
    a1 = clean.loc[~clean["cell"].isin(bottlenecks), "delivery_min"]
    b1 = clean.loc[clean["cell"].isin(bottlenecks), "delivery_min"]
    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p_one_tail = welch_test(a1, b1)
    test1_reject_h0 = bool(test1_p_one_tail < 0.05)

    a2 = clean.loc[clean["cluster"] == "Thane", "delivery_min"]
    b2 = clean.loc[clean["cluster"] == "Powai", "delivery_min"]
    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p_one_tail = welch_test(a2, b2)
    test2_reject_h0 = bool(test2_p_one_tail < 0.05)

    results = {
        "cells_with_150_or_more": int(len(cell_table)),
        "bottleneck_1": bottlenecks[0],
        "bottleneck_1_on_time_pct": float(cell_table.loc[bottlenecks[0], "on_time_pct"]),
        "bottleneck_2": bottlenecks[1],
        "bottleneck_2_on_time_pct": float(cell_table.loc[bottlenecks[1], "on_time_pct"]),
        "bottleneck_3": bottlenecks[2],
        "bottleneck_3_on_time_pct": float(cell_table.loc[bottlenecks[2], "on_time_pct"]),
        "fourth_lowest_cell": fourth_lowest_cell,
        "fourth_lowest_on_time_pct": float(cell_table.loc[fourth_lowest_cell, "on_time_pct"]),
        "lowest_band": band_table.index[0],
        "lowest_band_on_time_pct": float(band_table.iloc[0]["on_time_pct"]),
        "lowest_category": category_table.index[0],
        "lowest_category_on_time_pct": float(category_table.iloc[0]["on_time_pct"]),
        "lowest_cluster": cluster_table.index[0],
        "lowest_cluster_on_time_pct": float(cluster_table.iloc[0]["on_time_pct"]),
        "bottleneck_orders": bottleneck_orders,
        "test1_mean_a": float(test1_mean_a),
        "test1_mean_b": float(test1_mean_b),
        "test1_t": float(test1_t),
        "test1_df": float(test1_df),
        "test1_p_one_tail": float(test1_p_one_tail),
        "test1_reject_h0": test1_reject_h0,
        "test2_mean_a": float(test2_mean_a),
        "test2_mean_b": float(test2_mean_b),
        "test2_t": float(test2_t),
        "test2_df": float(test2_df),
        "test2_p_one_tail": float(test2_p_one_tail),
        "test2_reject_h0": test2_reject_h0,
    }

    lines = [f"{k} = {fmt(v)}" for k, v in results.items()]
    (out_path / "part_b_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return results


if __name__ == "__main__":
    run_part_b("data/orders_raw.csv", "outputs")