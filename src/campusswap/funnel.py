"""Conversion funnel analysis."""
import pandas as pd

FUNNEL = [
    ("home_page_viewed", "Home visit"),
    ("login_page_viewed", "Login page"),
    ("dsu_email_verified", "DSU verified"),
    ("listings_browsed", "Browsed listings"),
    ("item_listed", "Item listed"),
    ("seller_contacted", "Seller contacted"),
    ("item_sold", "Item sold"),
]


def funnel_table(df: pd.DataFrame) -> pd.DataFrame:
    """Unique users per funnel step with step conversion, drop-off and overall conversion (%)."""
    users = [df.loc[df["event"] == e, "distinct_id"].nunique() for e, _ in FUNNEL]
    t = pd.DataFrame({"step": [l for _, l in FUNNEL], "event": [e for e, _ in FUNNEL], "users": users})
    t["step_cr_pct"] = (t["users"] / t["users"].shift(1) * 100).fillna(100.0).round(1)
    t["drop_off_pct"] = (100 - t["step_cr_pct"]).round(1)
    t["users_lost"] = (t["users"].shift(1) - t["users"]).fillna(0).astype(int)
    t["overall_cr_pct"] = (t["users"] / t["users"].iloc[0] * 100).round(1)
    return t


def funnel_from_counts(counts, labels) -> pd.DataFrame:
    """Same table from plain counts (used for the Assignment 3 funnel)."""
    t = pd.DataFrame({"step": labels, "users": counts})
    t["step_cr_pct"] = (t["users"] / t["users"].shift(1) * 100).fillna(100.0).round(1)
    t["drop_off_pct"] = (100 - t["step_cr_pct"]).round(1)
    t["overall_cr_pct"] = (t["users"] / t["users"].iloc[0] * 100).round(1)
    return t


def largest_drop(t: pd.DataFrame) -> dict:
    """Step with the highest drop-off percentage."""
    r = t.iloc[1:].sort_values("drop_off_pct", ascending=False).iloc[0]
    return {"step": r["step"], "drop_off_pct": float(r["drop_off_pct"]), "users_lost": int(r["users_lost"]) if "users_lost" in r else None}


def funnel_by(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """Funnel user counts split by a user attribute such as platform."""
    out = {}
    for key, g in df.groupby(col):
        out[key] = [g.loc[g["event"] == e, "distinct_id"].nunique() for e, _ in FUNNEL]
    return pd.DataFrame(out, index=[l for _, l in FUNNEL])
