
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = PROJECT_ROOT / "data" / "interim"
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_table(filename):
    """Load an analytical CSV table."""
    return pd.read_csv(INPUT_DIR / filename)


def plot_overall_sentiment():
    df = load_table("core_sentiment_distribution.csv")

    fig, ax = plt.subplots(figsize=(8, 6))

    ax.bar(
        df["model_sentiment"],
        df["percentage"],
    )

    ax.set_title("Overall Sentiment Distribution")
    ax.set_xlabel("Sentiment")
    ax.set_ylabel("Percentage (%)")
    ax.set_ylim(0, 100)

    for i, value in enumerate(df["percentage"]):
        ax.text(i, value + 1, f"{value:.1f}%", ha="center")

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "overall_sentiment.png", dpi=300)
    plt.close(fig)


def plot_sentiment_by_language():
    df = load_table("core_sentiment_by_language.csv")

    ax = df.set_index("language")[
        ["negative", "neutral", "positive"]
    ].plot(
        kind="bar",
        figsize=(9, 6),
    )

    ax.set_title("Sentiment by Language")
    ax.set_xlabel("Language")
    ax.set_ylabel("Percentage (%)")
    ax.set_ylim(0, 100)
    ax.legend(title="Sentiment")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "sentiment_by_language.png", dpi=300)
    plt.close()


def plot_monthly_sentiment():
    df = load_table("core_monthly_sentiment.csv")

    fig, ax = plt.subplots(figsize=(11, 6))

    for sentiment in ["negative", "neutral", "positive"]:
        ax.plot(
            df["comment_month"],
            df[sentiment],
            marker="o",
            label=sentiment.capitalize(),
        )

    ax.set_title("Monthly Sentiment Trends")
    ax.set_xlabel("Month")
    ax.set_ylabel("Percentage (%)")
    ax.set_ylim(0, 100)
    ax.legend()
    ax.tick_params(axis="x", rotation=45)

    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "monthly_sentiment.png", dpi=300)
    plt.close(fig)


def plot_confidence_sensitivity():
    df = load_table("core_confidence_sensitivity.csv")

    ax = df.set_index("model_sentiment")[
        ["all_comments", "high_confidence_only"]
    ].plot(
        kind="bar",
        figsize=(9, 6),
    )

    ax.set_title("Sentiment Classification: Confidence Sensitivity")
    ax.set_xlabel("Sentiment")
    ax.set_ylabel("Percentage (%)")
    ax.set_ylim(0, 100)
    ax.legend(title="Sample")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "confidence_sensitivity.png", dpi=300)
    plt.close()


def generate_all_charts():
    """Generate all core analytical figures."""

    plot_overall_sentiment()
    plot_sentiment_by_language()
    plot_monthly_sentiment()
    plot_confidence_sensitivity()

    print(f"Charts saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    generate_all_charts()
