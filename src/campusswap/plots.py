"""Matplotlib charts used in the README and reports (A2 = green, A3 = orange)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from . import abtest

G, O, RED, GREY = "#1B7F5C", "#E07B2D", "#C0392B", "#8A8F98"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 110})


def _save(fig, out, name):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    p = out / name
    fig.tight_layout(); fig.savefig(p, dpi=160); plt.close(fig)
    return p


def funnel_chart(t, out, name="01_funnel_a2.png"):
    fig, ax = plt.subplots(figsize=(8.5, 4.4))
    colors = [G] * (len(t) - 1) + [RED]
    ax.barh(t["step"][::-1], t["users"][::-1], color=colors[::-1])
    for i, (u, cr, ov) in enumerate(zip(t["users"][::-1], t["step_cr_pct"][::-1], t["overall_cr_pct"][::-1])):
        ax.text(u + 2, i, f"{u} users | step {cr}% | overall {ov}%", va="center", fontsize=8.5)
    ax.set_xlim(0, t["users"].max() * 1.75); ax.set_xlabel("Unique users")
    ax.set_title("CampusSwap conversion funnel (Assignment 2 baseline)", fontweight="bold")
    return _save(fig, out, name)


def funnel_compare(a2, a3, out, name="02_funnel_a2_vs_a3.png"):
    fig, ax = plt.subplots(figsize=(9, 4.8)); y = np.arange(len(a2)); h = .38
    ax.barh(y - h / 2, a2["overall_cr_pct"], h, color=G, label=f"A2 baseline ({a2['users'].iloc[0]} users)")
    ax.barh(y + h / 2, a3["overall_cr_pct"], h, color=O, label=f"A3 improved ({a3['users'].iloc[0]} users)")
    for i in range(len(a2)):
        ax.text(a2["overall_cr_pct"].iloc[i] + 1, i - h / 2, f"{a2['users'].iloc[i]} ({a2['overall_cr_pct'].iloc[i]}%)", va="center", fontsize=8)
        ax.text(a3["overall_cr_pct"].iloc[i] + 1, i + h / 2, f"{a3['users'].iloc[i]} ({a3['overall_cr_pct'].iloc[i]}%)", va="center", fontsize=8)
    ax.set_yticks(y); ax.set_yticklabels(a2["step"]); ax.invert_yaxis(); ax.set_xlim(0, 125)
    ax.set_xlabel("% of users entering the funnel"); ax.legend(loc="lower right"); ax.set_title("Funnel: Assignment 2 vs Assignment 3", fontweight="bold")
    return _save(fig, out, name)


def retention_curves(ret, a3, out, name="03_retention_curves.png"):
    fig, ax = plt.subplots(figsize=(8, 4.6)); weeks = [c for c in ret.columns if c.startswith("week")]
    for c, row in ret.iterrows():
        v = row[weeks].dropna(); ax.plot(range(len(v)), v, color=G, alpha=.35, marker="o", ms=3)
    for c, row in a3.iterrows():
        v = row[weeks].dropna().astype(float); ax.plot(range(len(v)), v, color=O, ls="--", marker="s", ms=4, label=c)
    ax.set_xticks(range(5)); ax.set_xticklabels([f"W{i}" for i in range(5)]); ax.set_ylim(0, 105); ax.set_ylabel("Students returning (%)")
    ax.plot([], [], color=G, alpha=.6, label="A2 cohorts (green)"); ax.legend(fontsize=8); ax.grid(alpha=.3)
    ax.set_title("Weekly cohort retention", fontweight="bold")
    return _save(fig, out, name)


def retention_heatmap(ret, a3, out, name="04_retention_heatmap.png"):
    import pandas as pd
    weeks = [f"week{i}" for i in range(5)]
    m = pd.concat([ret[weeks], a3[weeks].astype(float)])
    fig, ax = plt.subplots(figsize=(7.5, 4.2)); im = ax.imshow(m.values.astype(float), cmap="YlGn", vmin=20, vmax=100, aspect="auto")
    for i in range(m.shape[0]):
        for j in range(m.shape[1]):
            v = m.values[i, j]
            if v == v: ax.text(j, i, f"{v:.1f}%", ha="center", va="center", fontsize=8.5, color="w" if v > 85 else "k")
    ax.set_xticks(range(5)); ax.set_xticklabels([f"W{i}" for i in range(5)]); ax.set_yticks(range(m.shape[0])); ax.set_yticklabels(m.index)
    ax.axhline(len(ret) - .5, color="k", lw=2); ax.set_title("Cohort retention heatmap (above line: A2, below: A3)", fontweight="bold", fontsize=10)
    return _save(fig, out, name)


def churn_chart(avg_ret, out, name="05_churn.png"):
    fig, ax = plt.subplots(figsize=(6.5, 4)); x = range(len(avg_ret))
    ax.plot(x, avg_ret.values, color=G, marker="o", lw=2.5, label="Retained"); ax.plot(x, 100 - avg_ret.values, color=RED, marker="o", ls="--", lw=2, label="Churned")
    for i, v in enumerate(avg_ret.values): ax.text(i, v + 3, f"{v}%", ha="center", fontsize=8.5)
    ax.set_xticks(list(x)); ax.set_xticklabels([f"W{i}" for i in x]); ax.set_ylim(0, 110); ax.legend(); ax.grid(alpha=.3)
    ax.set_title("A2 retention vs churn (user-weighted average)", fontweight="bold")
    return _save(fig, out, name)


def platform_funnel(fb, out, name="06_funnel_by_platform.png"):
    fig, ax = plt.subplots(figsize=(8, 4.4)); x = np.arange(len(fb)); w = .38
    ax.bar(x - w / 2, fb["mobile_web"], w, color=O, label="Mobile web"); ax.bar(x + w / 2, fb["desktop_web"], w, color=GREY, label="Desktop web")
    ax.set_xticks(x); ax.set_xticklabels(fb.index, rotation=25, ha="right"); ax.legend(); ax.set_ylabel("Unique users")
    ax.set_title("Funnel by platform (A2)", fontweight="bold")
    return _save(fig, out, name)


def category_chart(cat, out, name="07_category_listed_vs_sold.png"):
    fig, ax = plt.subplots(figsize=(8, 4.2)); x = np.arange(len(cat)); w = .4
    ax.bar(x - w / 2, cat["listed"], w, color=G, label="Listed"); ax.bar(x + w / 2, cat["sold"], w, color=O, label="Sold")
    ax.set_xticks(x); ax.set_xticklabels(cat.index, rotation=25, ha="right"); ax.legend(); ax.set_title("Listings vs sales by category (A2)", fontweight="bold")
    return _save(fig, out, name)


def ab_chart(s, out, name="08_ab_conversion_ci.png"):
    fig, ax = plt.subplots(figsize=(6, 4.4))
    for i, (k, c, lab) in enumerate([("control", G, "Control A\n(12 of 42)"), ("treatment", O, "Treatment B\n(7 of 12)")]):
        r = s[k]; lo, hi = r["wilson_ci"]
        ax.bar(i, r["rate"] * 100, .55, color=c); ax.errorbar(i, r["rate"] * 100, yerr=[[(r["rate"] - lo) * 100], [(hi - r["rate"]) * 100]], color="k", capsize=6)
        ax.text(i, hi * 100 + 2, f"{r['rate'] * 100:.2f}%", ha="center", fontweight="bold")
    ax.set_xticks([0, 1]); ax.set_xticklabels(["Control A\n(12 of 42)", "Treatment B\n(7 of 12)"]); ax.set_ylim(0, 100); ax.set_ylabel("Inquiry-to-sale conversion (%)")
    ax.set_title(f"A/B result: +{s['abs_lift_pts']:.1f} pts, p = {s['p_two_sided']:.3f}", fontweight="bold")
    return _save(fig, out, name)


def ztest_power(s, out, name="09_ztest_and_power.png"):
    fig, ax = plt.subplots(1, 2, figsize=(10.5, 4)); z = s["z"]; xs = np.linspace(-4, 4, 400); pdf = stats.norm.pdf(xs)
    ax[0].plot(xs, pdf, color="k"); ax[0].fill_between(xs, pdf, where=xs >= z, color=O, alpha=.8, label=f"one-sided p = {s['p_one_sided']:.3f}")
    ax[0].fill_between(xs, pdf, where=xs <= -z, color=O, alpha=.35, label=f"two-sided p = {s['p_two_sided']:.3f}"); ax[0].axvline(z, color=O, ls="--"); ax[0].axvline(1.96, color=GREY, ls=":")
    ax[0].set_title(f"Two-proportion z-test (z = {z:.3f})", fontweight="bold"); ax[0].legend(fontsize=8); ax[0].set_xlabel("z")
    p1, p2 = s["control"]["rate"], s["treatment"]["rate"]; n = np.arange(5, 81)
    ax[1].plot(n, [abtest.power_two_prop(p1, p2, k, k) * 100 for k in n], color=O, lw=2.5, label="Observed effect (+29.8 pts)")
    ax[1].plot(n, [abtest.power_two_prop(p1, .45, k, k) * 100 for k in n], color=G, lw=2.5, label="Conservative effect (+16 pts)")
    ax[1].axhline(80, color=GREY, ls="--"); ax[1].axvline(12, color="k", ls=":"); ax[1].text(13, 5, "treatment n = 12", fontsize=8)
    ax[1].set_xlabel("Inquiries per variation"); ax[1].set_ylabel("Power (%)"); ax[1].set_title("Power vs sample size (alpha 0.05)", fontweight="bold"); ax[1].legend(fontsize=8, loc="lower right")
    return _save(fig, out, name)


def daily_events(df, out, name="10_daily_events.png"):
    d = df.groupby(["date", "event"]).size().unstack(fill_value=0)
    fig, ax = plt.subplots(figsize=(9, 4))
    for e, c in [("home_page_viewed", "#1f77b4"), ("item_listed", G), ("seller_contacted", O), ("item_sold", RED)]:
        if e in d: ax.plot(d.index, d[e], marker="o", ms=3, label=e, color=c)
    ax.legend(fontsize=8); ax.set_ylabel("Events per day"); ax.set_title("Daily event trends (A2 export)", fontweight="bold"); fig.autofmt_xdate()
    return _save(fig, out, name)


def campus_chart(out, name="11_campus_mix.png"):
    fig, ax = plt.subplots(figsize=(5.6, 4))
    w, _ = ax.pie([128, 8, 6], colors=[G, O, "#C9A227"], startangle=90, wedgeprops=dict(width=.45, edgecolor="w"))
    ax.legend(w, ["DSU 128 (90.1%)", "DSATM 8 (5.6%)", "DSI 6 (4.2%)"], loc="lower center", bbox_to_anchor=(.5, -.12), fontsize=8.5)
    ax.set_title("Verified students by campus (n = 142)", fontweight="bold")
    return _save(fig, out, name)
