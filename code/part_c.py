import sys
sys.path.insert(0, ".")

from pathlib import Path
from helpers import fmt, ols_report
from part_a import clean_part_a


def run_part_c(raw_path="data/orders_raw.csv", out_dir="outputs"):
    clean, part_a = clean_part_a(raw_path)
    out_path = Path(out_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    # C.1 Predictor correlations and full OLS model
    predictors = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
    corr = clean[predictors].corr()
    corr_riders_evening_peak = float(corr.loc["riders_per_open_order", "evening_peak"])
    corr_items_distance = float(corr.loc["items", "distance_km"])

    full_tbl, full_r2, _ = ols_report(clean[predictors], clean["delivery_min"])
    full_model_coef_evening_peak = float(full_tbl.loc["evening_peak", "coef"])
    full_model_coef_riders = float(full_tbl.loc["riders_per_open_order", "coef"])

    # Final OLS model (dropping collinear riders_per_open_order)
    final_preds = ["items", "distance_km", "evening_peak", "fruits_veg"]
    reg_tbl, model_r2, model_n = ols_report(clean[final_preds], clean["delivery_min"])
    reg_out = reg_tbl.loc[["intercept", "items", "distance_km", "evening_peak", "fruits_veg"]].copy()
    reg_out.to_csv(out_path / "part_c_regression.csv", index_label="term", float_format="%.4f")

    coef_intercept = float(reg_tbl.loc["intercept", "coef"])
    coef_items = float(reg_tbl.loc["items", "coef"])
    coef_distance_km = float(reg_tbl.loc["distance_km", "coef"])
    coef_evening_peak = float(reg_tbl.loc["evening_peak", "coef"])
    coef_fruits_veg = float(reg_tbl.loc["fruits_veg", "coef"])

    # C.2 Candidate fixes sized in estimated minutes saved (4 weeks)
    fixes = [
        ("evening_peak_capacity", coef_evening_peak * part_a["evening_peak_orders"]),
        ("fruits_veg_picking", coef_fruits_veg * part_a["fruits_veg_orders"]),
        ("shorter_radius_0_5km", coef_distance_km * 0.5 * model_n),
    ]
    fixes_sorted = sorted(fixes, key=lambda x: x[1], reverse=True)

    # Row-wise predictions and residuals via apply
    def predict_row(row):
        return (
            coef_intercept
            + coef_items * row["items"]
            + coef_distance_km * row["distance_km"]
            + coef_evening_peak * row["evening_peak"]
            + coef_fruits_veg * row["fruits_veg"]
        )

    clean["prediction"] = clean.apply(predict_row, axis=1)
    clean["residual"] = clean["delivery_min"] - clean["prediction"]

    res_by_cluster = (
        clean.groupby("cluster")["residual"]
        .mean()
        .sort_values(ascending=False)
        .to_frame(name="residual")
    )
    res_by_cluster.to_csv(
        out_path / "part_c_residual_by_cluster.csv",
        index_label="cluster",
        float_format="%.4f",
    )

    flagged = sorted(res_by_cluster[res_by_cluster["residual"] > 0.5].index.tolist())
    flagged_str = "; ".join(flagged) if flagged else "none"
    top_residual_cluster = res_by_cluster.index[0]
    top_residual_cluster_mean = float(res_by_cluster.iloc[0]["residual"])

    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,
        "full_model_r2": float(full_r2),
        "full_model_coef_evening_peak": full_model_coef_evening_peak,
        "full_model_coef_riders": full_model_coef_riders,
        "model_n": int(model_n),
        "model_r2": float(model_r2),
        "coef_intercept": coef_intercept,
        "p_intercept": float(reg_tbl.loc["intercept", "p_value"]),
        "coef_items": coef_items,
        "p_items": float(reg_tbl.loc["items", "p_value"]),
        "coef_distance_km": coef_distance_km,
        "p_distance_km": float(reg_tbl.loc["distance_km", "p_value"]),
        "coef_evening_peak": coef_evening_peak,
        "p_evening_peak": float(reg_tbl.loc["evening_peak", "p_value"]),
        "coef_fruits_veg": coef_fruits_veg,
        "p_fruits_veg": float(reg_tbl.loc["fruits_veg", "p_value"]),
        "fix_rank_1": fixes_sorted[0][0],
        "fix_rank_1_minutes_saved": float(fixes_sorted[0][1]),
        "fix_rank_2": fixes_sorted[1][0],
        "fix_rank_2_minutes_saved": float(fixes_sorted[1][1]),
        "fix_rank_3": fixes_sorted[2][0],
        "fix_rank_3_minutes_saved": float(fixes_sorted[2][1]),
        "clusters_flagged_residual_gt_0_5": flagged_str,
        "top_residual_cluster": top_residual_cluster,
        "top_residual_cluster_mean": top_residual_cluster_mean,
    }

    lines = [f"{k} = {fmt(v)}" for k, v in results.items()]
    (out_path / "part_c_results.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return results


if __name__ == "__main__":
    run_part_c("data/orders_raw.csv", "outputs")