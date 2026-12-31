# Iran–US Conflict: Multilingual YouTube Sentiment Analysis

## Project Overview

This project examines sentiment expressed in YouTube comments associated with the Iran–United States conflict between 28 February and 21 August 2026.

It compares English-, Persian-, and Arabic-language discussions and explores how expressed sentiment varied across language groups and over time, including in relation to selected geopolitical and economic developments.

The study uses multilingual sentiment classification and descriptive statistical analysis. It focuses on expressed textual sentiment rather than inferring users' political positions or national identities.

## Research Question

How did sentiment expressed in YouTube discussions associated with the Iran–United States conflict vary over the observation period, and what differences can be observed across English-, Persian-, and Arabic-language comments?

## Data and Scope

- **Platform:** YouTube
- **Collection method:** YouTube Data API v3
- **Videos selected:** 106
- **Videos contributing comments:** 105
- **Unique top-level comments collected:** 22,442
- **Comments classified in the three target languages:** 18,958
- **Core-period comments:** 13,904
- **Supplementary later-period comments:** 5,054
- **Core observation period:** 28 February–21 August 2026

Video selection was based on relevant search queries and publication dates. Comment collection was limited to a maximum of five API pages per video. The API returned comments in newest-first order; therefore, the collected comments do not constitute a random or complete sample.

Only top-level comments were collected. Replies were not systematically retrieved.

## Methodology

The research workflow consisted of the following stages:

1. **Video discovery:** Identify relevant YouTube videos using predefined search criteria.
2. **Comment collection:** Retrieve publicly available top-level comments through the official YouTube Data API v3.
3. **Preprocessing:** Clean comment text, preserve relevant metadata and timestamps, and detect language.
4. **Sentiment classification:** Apply a multilingual transformer model to classify comments as negative, neutral, or positive.
5. **Descriptive analysis:** Examine overall sentiment distributions and differences across languages and time periods.
6. **Robustness and sensitivity analysis:** Examine alternative confidence thresholds and aggregation approaches.
7. **Contextual analysis:** Explore relationships between sentiment patterns and selected geopolitical events, internet restrictions, and economic indicators.
8. **Exploratory validation:** Compare model predictions against a small AI-assisted reference sample reviewed and approved by the researcher.

Sentiment and political stance are treated as distinct concepts. Experimental stance-classification results were excluded from the principal findings because of concerns about classification reliability and construct validity.

## Models and Tools

- **Sentiment classification:** `Horizon-Labs/multilingual-sentiment-base`
- **Language detection:** `langdetect`
- **Experimental stance classification:** `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`
- **Data collection:** YouTube Data API v3
- **Programming language:** Python
- **Analytical environment:** Jupyter Notebook
- **Data analysis and visualisation:** Python-based analytical and plotting libraries

The stance-classification model was tested experimentally but excluded from the main findings.

## Main Findings

- Negative sentiment accounted for **59.62%** of the 13,904 comments in the core-period analysis.
- English-language comments had the highest negative sentiment share (**64.40%**), followed by Persian (**59.60%**) and Arabic (**50.89%**).
- The supplementary later-period sample had a negative sentiment share of **64.52%**.
- Among predictions with a model confidence score of at least 0.70, negative sentiment accounted for **65.16%**.
- Brent crude oil prices initially showed a negative association with weekly negative sentiment, but this relationship weakened and lost statistical significance in the low-volume sensitivity analysis.
- Weeks containing selected geopolitical events did not demonstrate a higher negative sentiment share than weeks without recorded events.

These findings are descriptive and exploratory. They should not be interpreted as representative measurements of national public opinion or as evidence of causal relationships.

## Limitations

- YouTube commenters are not representative of the Iranian, American, or global public.
- Video selection, channel audiences, platform recommendation systems, and API collection limits may introduce selection bias.
- The five-page collection cap and newest-first ordering mean that the collected comments are not a random sample.
- The main analysis covers top-level comments only.
- Language detection may be less reliable for short comments, slang, and mixed-language text.
- Sentiment classification measures expressed textual tone, not political support for Iran, the United States, or other actors.
- The exploratory validation sample consisted of 90 comments. Its AI-assisted reference labels were reviewed and approved by the researcher but do not constitute an independent human-annotated gold standard.
- Model confidence scores were not independently calibrated probabilities of correctness.
- Economic and geopolitical event comparisons are exploratory and do not establish causal relationships.
- Persian-language comments cannot automatically be attributed to users residing in Iran. Nationality and geographical origin cannot be inferred from language alone.

## Repository Structure

```text
iran-us-public-opinion-analytics/
├── data/
│   ├── raw/                 # Raw collection data
│   ├── interim/             # Intermediate datasets and analytical results
│   └── processed/           # Processed data and sentiment predictions
├── docs/
│   └── PROJECT_DOCUMENTATION.md
├── notebooks/               # Data exploration and API notebooks
├── outputs/
│   ├── figures/             # Final analytical figures
│   └── reports/             # Supplementary analytical CSV outputs
├── reports/
│   ├── research_report.md   # Full research report
│   └── final_findings_summary.csv
├── src/
│   ├── analysis/             # Analytical modules
│   └── visualization/        # Figure-generation modules
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Reproducibility

### 1. Clone the repository

```bash
git clone <repository-url>
cd iran-us-public-opinion-analytics
```

### 2. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the YouTube API

Create a `.env` file in the project root and add your YouTube Data API v3 key:

```text
YOUTUBE_API_KEY=your_api_key_here
```

Never publish your API key or `.env` file.

### 5. Run the notebooks

```bash
jupyter lab
```

The notebooks in `notebooks/` contain the project's exploratory and data-collection workflows.

### 6. Run the main analytical script

After preparing the required processed sentiment predictions, run:

```bash
python -m src.analysis.run_analysis
```

This command runs the analytical stage. It does not independently collect YouTube comments or perform sentiment-model inference from raw data.

## Documentation

- `docs/PROJECT_DOCUMENTATION.md` — technical documentation covering the project workflow, data processing, NLP methodology, statistical analysis, findings, limitations, and reproducibility.
- `reports/research_report.md` — the complete research report, including empirical findings, interpretation, and methodological limitations.