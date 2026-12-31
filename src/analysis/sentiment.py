
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DEFAULT_INPUT = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "youtube_sentiment_predictions.csv"
)

PERIOD_START = pd.Timestamp("2026-02-28", tz="UTC")
PERIOD_END = pd.Timestamp("2026-08-22", tz="UTC")

SENTIMENT_LABELS = ["negative", "neutral", "positive"]


def load_predictions(file_path=DEFAULT_INPUT):
    """Load saved multilingual sentiment predictions."""

    df = pd.read_csv(file_path)

    required_columns = [
        "published_at",
        "language",
        "model_sentiment",
        "model_confidence",
    ]

    missing = set(required_columns) - set(df.columns)

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["comment_datetime"] = pd.to_datetime(
        df["published_at"],
        utc=True,
        errors="coerce",
    )

    return df


def split_periods(df):
    """Separate core-period comments from later reactions."""

    valid = df.dropna(subset=["comment_datetime"]).copy()

    core = valid[
        (valid["comment_datetime"] >= PERIOD_START)
        & (valid["comment_datetime"] < PERIOD_END)
    ].copy()

    later = valid[
        valid["comment_datetime"] >= PERIOD_END
    ].copy()

    before = valid[
        valid["comment_datetime"] < PERIOD_START
    ].copy()

    return core, later, before


def sentiment_distribution(df):
    """Calculate sentiment counts and percentages."""

    counts = (
        df["model_sentiment"]
        .value_counts()
        .reindex(SENTIMENT_LABELS, fill_value=0)
    )

    result = pd.DataFrame({
        "count": counts,
        "percentage": (
            counts / len(df) * 100
        ).round(2) if len(df) else 0,
    })

    return result


def sentiment_by_language(df):
    """Calculate sentiment percentages by language."""

    result = pd.crosstab(
        df["language"],
        df["model_sentiment"],
        normalize="index",
    ).mul(100).round(2)

    result["total_comments"] = df.groupby("language").size()

    return result


def monthly_sentiment(df):
    """Calculate monthly sentiment percentages."""

    data = df.copy()

    data["comment_month"] = (
        data["comment_datetime"]
        .dt.tz_convert(None)
        .dt.to_period("M")
        .astype(str)
    )

    result = pd.crosstab(
        data["comment_month"],
        data["model_sentiment"],
        normalize="index",
    ).mul(100).round(2)

    result["total_comments"] = (
        data.groupby("comment_month").size()
    )

    return result


def confidence_sensitivity(df, threshold=0.70):
    """Compare all predictions with high-confidence predictions."""

    high_confidence = df[
        df["model_confidence"] >= threshold
    ]

    result = pd.DataFrame({
        "all_comments": (
            df["model_sentiment"].value_counts(normalize=True) * 100
        ),
        "high_confidence_only": (
            high_confidence["model_sentiment"]
            .value_counts(normalize=True) * 100
        ),
    }).reindex(SENTIMENT_LABELS).round(2)

    return result
