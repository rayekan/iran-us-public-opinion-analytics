from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. Project paths and research dates
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = ROOT / "data/processed/youtube_sentiment_predictions.csv"
OUTPUT_DIR = ROOT / "outputs/reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

START_DATE = pd.Timestamp("2026-02-28", tz="UTC")
END_DATE = pd.Timestamp("2026-08-22", tz="UTC")

INTERNET_RESTORATION = pd.Timestamp("2026-05-26", tz="UTC")

# Approximate Minab school strike interval:
# 10:30–11:30 Iran time = 07:00–08:00 UTC
MINAB_START = pd.Timestamp("2026-02-28 07:00:00", tz="UTC")
MINAB_END = pd.Timestamp("2026-02-28 08:00:00", tz="UTC")


# --------------------------------------------------
# 2. Load and prepare data
# --------------------------------------------------

df = pd.read_csv(INPUT_FILE)

df["published_at"] = pd.to_datetime(
    df["published_at"],
    errors="coerce",
    utc=True
)

df = df.dropna(
    subset=["published_at", "language", "model_sentiment"]
).copy()

df = df[
    (df["published_at"] >= START_DATE)
    & (df["published_at"] < END_DATE)
].copy()

df["comment_date"] = df["published_at"].dt.floor("D")

df["internet_period"] = (
    df["published_at"]
    .apply(
        lambda x: (
            "Near-total international shutdown"
            if x < INTERNET_RESTORATION
            else "Partial restoration period"
        )
    )
)

df["is_negative"] = (
    df["model_sentiment"].str.lower() == "negative"
).astype(int)

df["is_positive"] = (
    df["model_sentiment"].str.lower() == "positive"
).astype(int)

df["is_neutral"] = (
    df["model_sentiment"].str.lower() == "neutral"
).astype(int)

print("\nDataset overview")
print("----------------")
print("Comments in research period:", len(df))
print("Date range:", df["published_at"].min(), "to", df["published_at"].max())
print("Languages:", df["language"].value_counts().to_dict())


# --------------------------------------------------
# 3. Daily sentiment trends
# --------------------------------------------------

daily = (
    df.groupby("comment_date")
    .agg(
        total_comments=("model_sentiment", "size"),
        negative_comments=("is_negative", "sum"),
        positive_comments=("is_positive", "sum"),
        neutral_comments=("is_neutral", "sum")
    )
    .reset_index()
)

daily["negative_pct"] = (
    daily["negative_comments"] / daily["total_comments"] * 100
)

daily["positive_pct"] = (
    daily["positive_comments"] / daily["total_comments"] * 100
)

daily["neutral_pct"] = (
    daily["neutral_comments"] / daily["total_comments"] * 100
)

# Seven-day rolling percentage, weighted by comment volume
daily = daily.sort_values("comment_date")

daily["rolling_7d_comments"] = (
    daily["total_comments"].rolling(7, min_periods=1).sum()
)

daily["rolling_7d_negative_pct"] = (
    daily["negative_comments"].rolling(7, min_periods=1).sum()
    / daily["rolling_7d_comments"]
    * 100
)

daily.to_csv(
    OUTPUT_DIR / "minab_daily_sentiment_trend.csv",
    index=False
)


# --------------------------------------------------
# 4. Weekly sentiment trends by language
# --------------------------------------------------

df["comment_week"] = (
    df["published_at"]
    .dt.to_period("W")
    .astype(str)
)

weekly = (
    df.groupby(["comment_week", "language"])
    .agg(
        total_comments=("model_sentiment", "size"),
        negative_comments=("is_negative", "sum"),
        positive_comments=("is_positive", "sum"),
        neutral_comments=("is_neutral", "sum")
    )
    .reset_index()
)

weekly["negative_pct"] = (
    weekly["negative_comments"] / weekly["total_comments"] * 100
)

weekly["positive_pct"] = (
    weekly["positive_comments"] / weekly["total_comments"] * 100
)

weekly["neutral_pct"] = (
    weekly["neutral_comments"] / weekly["total_comments"] * 100
)

weekly.to_csv(
    OUTPUT_DIR / "minab_weekly_sentiment_by_language.csv",
    index=False
)


# --------------------------------------------------
# 5. Internet shutdown vs partial restoration
# --------------------------------------------------

phase_summary = (
    df.groupby(["internet_period", "language"])
    .agg(
        total_comments=("model_sentiment", "size"),
        negative_comments=("is_negative", "sum"),
        positive_comments=("is_positive", "sum"),
        neutral_comments=("is_neutral", "sum")
    )
    .reset_index()
)

phase_summary["negative_pct"] = (
    phase_summary["negative_comments"]
    / phase_summary["total_comments"] * 100
)

phase_summary["positive_pct"] = (
    phase_summary["positive_comments"]
    / phase_summary["total_comments"] * 100
)

phase_summary["neutral_pct"] = (
    phase_summary["neutral_comments"]
    / phase_summary["total_comments"] * 100
)

phase_summary.to_csv(
    OUTPUT_DIR / "internet_shutdown_sentiment_comparison.csv",
    index=False
)


# Overall comparison, without language separation
overall_phase = (
    df.groupby("internet_period")
    .agg(
        total_comments=("model_sentiment", "size"),
        negative_comments=("is_negative", "sum"),
        positive_comments=("is_positive", "sum"),
        neutral_comments=("is_neutral", "sum")
    )
    .reset_index()
)

overall_phase["negative_pct"] = (
    overall_phase["negative_comments"]
    / overall_phase["total_comments"] * 100
)

overall_phase["positive_pct"] = (
    overall_phase["positive_comments"]
    / overall_phase["total_comments"] * 100
)

overall_phase["neutral_pct"] = (
    overall_phase["neutral_comments"]
    / overall_phase["total_comments"] * 100
)

overall_phase.to_csv(
    OUTPUT_DIR / "internet_shutdown_overall_comparison.csv",
    index=False
)


# --------------------------------------------------
# 6. Minab event-day timing analysis
# --------------------------------------------------

event_day = df[
    df["published_at"].dt.date
    == pd.Timestamp("2026-02-28").date()
].copy()

event_day["event_timing"] = "Before approximate strike window"

event_day.loc[
    (event_day["published_at"] >= MINAB_START)
    & (event_day["published_at"] < MINAB_END),
    "event_timing"
] = "During approximate strike window"

event_day.loc[
    event_day["published_at"] >= MINAB_END,
    "event_timing"
] = "After approximate strike window"

event_timing = (
    event_day.groupby(["event_timing", "language"])
    .agg(
        total_comments=("model_sentiment", "size"),
        negative_comments=("is_negative", "sum"),
        positive_comments=("is_positive", "sum"),
        neutral_comments=("is_neutral", "sum")
    )
    .reset_index()
)

event_timing["negative_pct"] = (
    event_timing["negative_comments"]
    / event_timing["total_comments"] * 100
)

event_timing.to_csv(
    OUTPUT_DIR / "minab_event_day_timing.csv",
    index=False
)


# --------------------------------------------------
# 7. Print key results
# --------------------------------------------------

print("\nInternet shutdown comparison")
print("----------------------------")
print(overall_phase.to_string(index=False))

print("\nLanguage-level comparison")
print("------------------------")
print(phase_summary.to_string(index=False))

print("\nMinab event-day timing")
print("---------------------")
print(event_timing.to_string(index=False))

print("\nDaily trend sample")
print("------------------")
print(daily.head(10).to_string(index=False))

print("\nAll outputs saved to:")
print(OUTPUT_DIR)

print("\nAnalysis completed successfully.")