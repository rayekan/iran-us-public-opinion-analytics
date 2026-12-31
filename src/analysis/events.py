
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

EVENTS_FILE = (
    PROJECT_ROOT
    / "data"
    / "interim"
    / "iran_us_event_timeline.csv"
)


def load_events(file_path=EVENTS_FILE):
    """Load the selected Iran-US conflict event timeline."""

    events = pd.read_csv(file_path)

    required_columns = [
        "event_date",
        "event_category",
        "event_description",
        "event_month",
    ]

    missing = set(required_columns) - set(events.columns)

    if missing:
        raise ValueError(f"Missing event columns: {missing}")

    return events


def summarize_events(events):
    """Aggregate selected events by month."""

    summary = (
        events.groupby("event_month")
        .agg(
            event_count=("event_description", "count"),
            event_categories=(
                "event_category",
                lambda x: ", ".join(sorted(set(x))),
            ),
            key_events=(
                "event_description",
                lambda x: " | ".join(x),
            ),
        )
        .reset_index()
    )

    return summary


def merge_sentiment_and_events(monthly_data, event_summary):
    """Combine monthly sentiment results with event counts."""

    sentiment = monthly_data.reset_index()

    result = sentiment.merge(
        event_summary,
        left_on="comment_month",
        right_on="event_month",
        how="left",
    )

    result = result.drop(columns=["event_month"])

    result["event_count"] = (
        result["event_count"]
        .fillna(0)
        .astype(int)
    )

    result["event_categories"] = (
        result["event_categories"].fillna("")
    )

    result["key_events"] = (
        result["key_events"].fillna("")
    )

    return result
