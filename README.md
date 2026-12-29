# Iran–US Conflict: Social Media Sentiment Analysis

## Project Overview

This project examines sentiment expressed in YouTube comments about the Iran–US conflict between 28 February and 21 August 2026.

The study compares English-, Persian-, and Arabic-language discussions and explores how sentiment patterns relate to selected political, military, diplomatic, and economic developments.

## Research Question

How did sentiment expressed in social media discussions about the Iran–US conflict vary over the study period, and what differences can be observed across English-, Persian-, and Arabic-language discussions?

## Data and Scope

- **Platform:** YouTube
- **Collection method:** YouTube Data API v3
- **Videos selected:** 106 videos published during the study period
- **Comments collected:** 22,442 top-level comments
- **Comments classified for sentiment:** 18,958 English, Persian, and Arabic comments
- **Core-period comments:** 13,904 comments published between 28 February and 21 August 2026
- **Later reactions:** 5,054 comments published after the core period

Videos were selected based on relevant search queries and their publication dates. Comment collection was limited to a maximum of five API pages per video. The API returned comments in newest-first order; therefore, the collected comments are not a random or complete sample.

Only top-level comments were collected. Replies were not comprehensively retrieved.

## Methodology

1. **Video discovery:** Identify relevant YouTube videos published during the study period.
2. **Data collection:** Retrieve public top-level comments using the official YouTube Data API v3.
3. **Preprocessing:** Clean comment text, preserve timestamps, and detect language.
4. **Sentiment classification:** Apply a multilingual transformer model to classify comments as negative, neutral, or positive.
5. **Comparative analysis:** Examine sentiment by language and over time, including monthly and weekly patterns.
6. **Robustness checks:** Compare results across confidence thresholds and alternative weighting approaches.
7. **Contextual analysis:** Compare sentiment patterns with selected political, military, diplomatic, and economic developments.

Sentiment and political stance are treated as different concepts. Experimental stance-classification models showed systematic bias, so their predictions were excluded from the main findings.

## Models and Tools

- **Sentiment analysis:** `Horizon-Labs/multilingual-sentiment-base`
- **Language detection:** `langdetect`
- **Experimental stance classification:** `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`
- **Data collection:** YouTube Data API v3
- **Programming language:** Python
- **Main analytical environment:** Jupyter Notebook

The stance-classification model was tested experimentally but excluded from the main findings because of systematic classification bias.

## Main Findings

- Negative sentiment represented **59.62%** of core-period classified comments.
- English-language comments had the highest negative share (**64.40%**), followed by Persian (**59.60%**) and Arabic (**50.89%**).
- Later reactions had a higher negative share (**64.52%**) than comments published during the core period.
- Among high-confidence predictions, the negative share was **65.16%**.
- The observed association between Brent crude prices and weekly negative sentiment was not robust to excluding low-volume weeks.
- Weeks containing selected political or military events did not show a higher negative share than weeks without recorded events.

## Limitations

- YouTube commenters are not representative of the Iranian, American, or global public.
- Video selection, channel audiences, and API collection limits may introduce selection bias.
- The five-page collection cap and newest-first ordering mean that comments are not a random sample.
- The main analysis covers top-level comments only.
- Language detection may be less reliable for short comments, slang, and mixed-language text.
- Sentiment classification measures textual tone, not political support for Iran or the United States.
- The validation labels were provisionally reviewed with model assistance and do not constitute an independent human gold standard.
- Economic and event comparisons are exploratory and do not establish causal relationships.
- Persian-language comments should not be treated as synonymous with Iranian users. Nationality or residence cannot be inferred from language alone.

## Repository Structure

```text
iran-us-public-opinion-analytics/
├── config/                  # Project configuration
├── data/
│   ├── interim/             # Intermediate and aggregated data
│   ├── processed/           # Processed analytical outputs
│   └── raw/                 # Raw data (excluded from public repository)
├── docs/                    # Research documentation
├── notebooks/               # Jupyter notebooks
├── reports/                 # Figures and summary results
├── src/                     # Reusable Python modules
├── tests/                   # Tests
├── .gitignore
└── README.md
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

Open the notebooks in the `notebooks/` directory and run the analysis.