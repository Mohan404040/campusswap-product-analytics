"""Loading and light cleaning of the CampusSwap event export."""
from pathlib import Path
import pandas as pd

EVENTS = ["home_page_viewed", "login_page_viewed", "dsu_email_verified", "session_started",
          "listings_browsed", "item_listed", "seller_contacted", "item_sold"]


def load_events(path="data/raw/campusswap_events.csv") -> pd.DataFrame:
    """Return the event log with a timezone-aware timestamp (IST) and a calendar date column."""
    df = pd.read_csv(Path(path))
    df["ts"] = pd.to_datetime(df["timestamp"], utc=True).dt.tz_convert("Asia/Kolkata")
    df["date"] = df["ts"].dt.date
    return df.sort_values("ts").reset_index(drop=True)


def dataset_summary(df: pd.DataFrame) -> dict:
    """Headline facts about the dataset (used in the README and tests)."""
    return {
        "events": int(len(df)),
        "users": int(df["distinct_id"].nunique()),
        "event_types": int(df["event"].nunique()),
        "first_event": str(df["ts"].min()),
        "last_event": str(df["ts"].max()),
        "platform_users": df.groupby("platform")["distinct_id"].nunique().to_dict(),
    }
