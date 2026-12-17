from pathlib import Path
import pytest
from campusswap import data, funnel, retention, segments

CSV = Path(__file__).resolve().parents[1] / "data/raw/campusswap_events.csv"


@pytest.fixture(scope="module")
def df():
    return data.load_events(CSV)


def test_dataset_shape(df):
    s = data.dataset_summary(df)
    assert s["events"] == 887 and s["users"] == 172 and s["event_types"] == 8


def test_funnel_counts(df):
    t = funnel.funnel_table(df)
    assert t["users"].tolist() == [172, 121, 120, 92, 60, 42, 12]
    assert t["overall_cr_pct"].iloc[-1] == 7.0
    assert funnel.largest_drop(t)["step"] == "Item sold"
    assert funnel.largest_drop(t)["drop_off_pct"] == 71.4


def test_retention_cohort_1(df):
    r = retention.weekly_retention(df)
    assert r.loc["Cohort 1", ["week1", "week2", "week3", "week4"]].tolist() == [60.0, 46.7, 36.7, 30.0]
    assert r.loc["Cohort 4", "week1"] == 67.9


def test_churn_is_complement(df):
    r = retention.weekly_retention(df)
    c = retention.churn_from_retention(r)
    assert c.loc["Cohort 1", "week1"] == 40.0


def test_platform_split(df):
    c = segments.contact_to_sale_by_platform(df)
    assert c.loc["mobile_web", "sold"] == 11 and c.loc["desktop_web", "sold"] == 1
    assert segments.sales_summary(df)["gmv_inr"] == 5980.0
