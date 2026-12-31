
from pathlib import Path

from src.analysis.sentiment import (
    load_predictions,
    split_periods,
    sentiment_distribution,
    sentiment_by_language,
    monthly_sentiment,
    confidence_sensitivity,
)

from src.analysis.events import (
    load_events,
    summarize_events,
    merge_sentiment_and_events,
)

from src.visualization.charts import generate_all_charts

PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "data" / "interim"



def main():
    """Run the complete core-period sentiment analysis."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("Loading sentiment predictions...")
    df = load_predictions()

    core, later, before = split_periods(df)

    print("\nDataset overview")
    print("----------------")
    print(f"Total comments: {len(df):,}")
    print(f"Core period: {len(core):,}")
    print(f"Later reactions: {len(later):,}")
    print(f"Before period: {len(before):,}")

    results = {
        "core_sentiment_distribution": sentiment_distribution(core),
        "core_sentiment_by_language": sentiment_by_language(core),
        "core_monthly_sentiment": monthly_sentiment(core),
        "core_confidence_sensitivity": confidence_sensitivity(core),
        "later_sentiment_distribution": sentiment_distribution(later),
    }

    print("\nAnalyzing event timeline...")

    events = load_events()
    event_summary = summarize_events(events)

    monthly_data = results["core_monthly_sentiment"]

    results["monthly_sentiment_event_analysis"] = (
        merge_sentiment_and_events(
            monthly_data,
            event_summary,
        )
    )

    results["event_summary"] = event_summary

    print("\nSaving analytical tables...")

    for name, table in results.items():
        output_path = OUTPUT_DIR / f"{name}.csv"

        save_index = name not in [
            "monthly_sentiment_event_analysis",
            "event_summary",
        ]

        table.to_csv(
            output_path,
            index=save_index,
            encoding="utf-8-sig",
        )

        print(f"Saved: {output_path.name}")

    print("\nGenerating visualizations...")
    generate_all_charts()

    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    main()