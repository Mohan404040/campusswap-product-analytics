"""Segment analysis: device, category and campus."""
import pandas as pd


def contact_to_sale_by_platform(df: pd.DataFrame) -> pd.DataFrame:
    """Of the users who contacted a seller, how many sold, by platform."""
    contacted = df[df["event"] == "seller_contacted"].groupby("platform")["distinct_id"].nunique()
    sold_users = set(df.loc[df["event"] == "item_sold", "distinct_id"])
    contact_users = df[df["event"] == "seller_contacted"].drop_duplicates("distinct_id")
    sold = contact_users[contact_users["distinct_id"].isin(sold_users)].groupby("platform")["distinct_id"].nunique()
    t = pd.DataFrame({"contacted": contacted, "sold": sold}).fillna(0).astype(int)
    t["contact_to_sale_pct"] = (t["sold"] / t["contacted"] * 100).round(1)
    return t


def category_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Listings, sales and average prices per category."""
    listed = df[df["event"] == "item_listed"].groupby("category").agg(listed=("item_id", "count"), avg_listed_price=("price_inr", "mean"))
    sold = df[df["event"] == "item_sold"].groupby("category").agg(sold=("item_id", "count"), sold_value=("price_inr", "sum"))
    t = listed.join(sold).fillna(0)
    t["sold"] = t["sold"].astype(int)
    t["sell_through_pct"] = (t["sold"] / t["listed"] * 100).round(1)
    t["avg_listed_price"] = t["avg_listed_price"].round(0)
    return t.sort_values("listed", ascending=False)


def platform_share(df: pd.DataFrame) -> pd.DataFrame:
    """Users and share per platform."""
    u = df.groupby("platform")["distinct_id"].nunique()
    return pd.DataFrame({"users": u, "share_pct": (u / u.sum() * 100).round(1)})


def sales_summary(df: pd.DataFrame) -> dict:
    """GMV and listing-fee revenue from the baseline export."""
    sold = df[df["event"] == "item_sold"]
    listed = df[df["event"] == "item_listed"]
    return {"items_sold": int(len(sold)), "gmv_inr": float(sold["price_inr"].sum()),
            "avg_sale_inr": float(sold["price_inr"].mean()), "median_sale_inr": float(sold["price_inr"].median()),
            "listings": int(len(listed)), "listing_fee_inr": float(listed["listing_fee_inr"].sum())}
