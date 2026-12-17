"""Run the full CampusSwap analysis: tables -> outputs/tables, charts -> outputs/figures, numbers -> outputs/results.json."""
import json, sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from campusswap import data, funnel, retention, segments, abtest, plots  # noqa: E402

FIG, TAB = ROOT / "outputs" / "figures", ROOT / "outputs" / "tables"
TAB.mkdir(parents=True, exist_ok=True)


def main():
    df = data.load_events(ROOT / "data/raw/campusswap_events.csv")
    summary = data.dataset_summary(df)

    # Funnel (A2 real export, A3 dashboard counts)
    ft = funnel.funnel_table(df)
    a3c = pd.read_csv(ROOT / "data/processed/a3_funnel_counts.csv")
    f3 = funnel.funnel_from_counts(a3c["users"], a3c["label"])
    ft.to_csv(TAB / "funnel_a2.csv", index=False); f3.to_csv(TAB / "funnel_a3.csv", index=False)

    # Retention and churn
    ret = retention.weekly_retention(df)
    a3 = pd.read_csv(ROOT / "data/processed/retention_a3_cohorts.csv").set_index("cohort")
    avg = retention.average_retention(ret)
    ret.to_csv(TAB / "retention_a2_cohorts.csv"); retention.churn_from_retention(ret).to_csv(TAB / "churn_a2_cohorts.csv")

    # Segments
    plat = segments.platform_share(df); c2s = segments.contact_to_sale_by_platform(df)
    cat = segments.category_summary(df); fb = funnel.funnel_by(df, "platform"); sales = segments.sales_summary(df)
    plat.to_csv(TAB / "platform_share.csv"); c2s.to_csv(TAB / "contact_to_sale_by_platform.csv"); cat.to_csv(TAB / "category_summary.csv"); fb.to_csv(TAB / "funnel_by_platform.csv")

    # A/B test
    ab = pd.read_csv(ROOT / "data/processed/ab_test_counts.csv")
    x1, n1 = int(ab.loc[0, "sales"]), int(ab.loc[0, "inquiries"]); x2, n2 = int(ab.loc[1, "sales"]), int(ab.loc[1, "inquiries"])
    s = abtest.summarize(x1, n1, x2, n2)
    verdict = abtest.decision(s["p_two_sided"], power_ok=s["power_current"] >= .8)

    # Charts
    plots.funnel_chart(ft, FIG); plots.funnel_compare(ft, f3, FIG); plots.retention_curves(ret, a3, FIG); plots.retention_heatmap(ret, a3, FIG)
    plots.churn_chart(avg, FIG); plots.platform_funnel(fb, FIG); plots.category_chart(cat, FIG); plots.ab_chart(s, FIG); plots.ztest_power(s, FIG)
    plots.daily_events(df, FIG); plots.campus_chart(FIG)

    clean = lambda o: json.loads(json.dumps(o, default=lambda v: float(v) if hasattr(v, "__float__") else str(v)))
    results = clean({"dataset": summary, "funnel_a2": ft.to_dict("records"), "funnel_a3": f3.to_dict("records"),
                     "largest_drop": funnel.largest_drop(ft), "avg_retention_csv": avg.to_dict(),
                     "contact_to_sale_by_platform": c2s.to_dict("index"), "sales": sales, "ab_test": s, "verdict": verdict})
    (ROOT / "outputs" / "results.json").write_text(json.dumps(results, indent=2))
    print("Dataset:", summary["events"], "events,", summary["users"], "users")
    print("Largest drop:", results["largest_drop"])
    print(f"A/B: lift +{s['abs_lift_pts']:.2f} pts | z={s['z']:.3f} p={s['p_two_sided']:.4f} | Fisher p={s['fisher_p']:.4f} | verdict: {verdict}")
    print("Figures written to", FIG)


if __name__ == "__main__":
    main()
