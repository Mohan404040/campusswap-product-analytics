"""Weekly cohort retention and churn."""
import pandas as pd


def weekly_retention(df: pd.DataFrame, cohort_col: str = "cohort") -> pd.DataFrame:
    """Retention % by signup cohort and week.

    A user's week 0 starts at their first event. A user counts as retained in week w if they start a
    session in that week. Weeks are shown up to the last week in which the cohort has session data.
    """
    first = df.groupby("distinct_id")["ts"].min().rename("first_ts")
    s = df[df["event"] == "session_started"].join(first, on="distinct_id")
    s["week"] = ((s["ts"] - s["first_ts"]).dt.days // 7).astype(int)
    rows = {}
    for cohort, g in s.groupby(cohort_col):
        n = df.loc[df[cohort_col] == cohort, "distinct_id"].nunique()
        last = g["week"].max()
        rows[cohort] = {f"week{w}": round(100 * g.loc[g["week"] == w, "distinct_id"].nunique() / n, 1) for w in range(last + 1)}
        rows[cohort]["users"] = n
    out = pd.DataFrame(rows).T
    return out[["users"] + [c for c in out.columns if c != "users"]]


def average_retention(ret: pd.DataFrame, weeks=4) -> pd.Series:
    """User-weighted average retention by week across cohorts that reached that week."""
    res = {}
    for w in range(weeks + 1):
        col = f"week{w}"
        sub = ret[col].dropna()
        res[col] = round((ret.loc[sub.index, col] * ret.loc[sub.index, "users"]).sum() / ret.loc[sub.index, "users"].sum(), 1)
    return pd.Series(res)


def churn_from_retention(ret: pd.DataFrame) -> pd.DataFrame:
    """Churn % = 100 - retention %."""
    c = 100 - ret.drop(columns="users")
    c.insert(0, "users", ret["users"])
    return c.round(1)
