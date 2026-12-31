# Project Documentation
## Global Public Opinion Analysis Regarding the Iran–US Conflict

**Project period:** 28 February – 21 August 2026
**Platform:** YouTube
**Languages:** English, Persian, and Arabic
**Primary analytical objective:** Examining temporal and cross-linguistic patterns in sentiment expressed in online discussions about the Iran–US conflict.

---

## 1. Project Overview

This project examines how sentiment expressed in YouTube discussions concerning the Iran–US conflict varied between 28 February and 21 August 2026.

The research uses multilingual comments to investigate temporal changes, differences between language groups, and potential associations with selected geopolitical events and economic indicators.

The project combines data collection through the YouTube Data API v3, automated language identification, multilingual sentiment classification, statistical analysis, and data visualization.

The primary objective is to provide a reproducible analytical framework for studying online conflict-related discourse. The collected comments are treated as observable expressions within a selected YouTube sample, not as a representative survey of global public opinion.

## 2. Research Questions

The project addresses four principal questions:

1. How did expressed sentiment toward the Iran–US conflict change during the research period?
2. Was expressed sentiment associated with financial and economic indicators?
3. Which observed variables and contextual factors showed the strongest relationships with sentiment patterns?
4. Did major political, military, diplomatic, or media-related developments coincide with changes in expressed sentiment?

Additional comparative analysis examines differences between English-, Persian-, and Arabic-language discussions.

## 3. Data Sources and Collection

### 3.1. Primary Data Source

The project uses the official YouTube Data API v3 to retrieve public comments from videos relevant to the Iran–US conflict.

YouTube was selected as an alternative to X because of practical API access and data collection constraints. It provides publicly accessible discussions associated with news coverage and geopolitical developments.

### 3.2. Video Selection

A total of 106 relevant videos were selected using topic-related search queries and publication dates.

Video selection was purposive rather than random. The objective was to collect relevant discussions across different channels and language environments.

### 3.3. Comment Collection

The collection process retrieved 22,442 unique top-level comments.

The API collection was subject to a maximum of five pages per video. Comments were retrieved using newest-first ordering.

Replies were not systematically collected.

These restrictions introduce potential selection and recency biases and must be considered when interpreting the findings.

### 3.4. Research Period

The principal analytical period covers:

- Start: 28 February 2026
- End: 21 August 2026

The analytical filter uses an inclusive start timestamp and an exclusive end timestamp of 22 August 2026 (UTC).

Comments outside this period were retained for separate contextual analysis where applicable and were not included in the core-period results.

## 4. Data Processing

The collected dataset was processed before sentiment analysis.

The main preparation stages included:

1. Loading collected comment records.
2. Preserving comment identifiers and video metadata.
3. Cleaning and preparing comment text.
4. Retaining publication timestamps.
5. Detecting comment language.
6. Restricting the principal multilingual analysis to English, Persian, and Arabic.
7. Preparing processed records for model inference.

The raw dataset contained 22,442 comments. Sentiment predictions were generated for 18,958 comments:

- English: 9,313
- Persian: 5,790
- Arabic: 3,855

The remaining 3,484 records were outside the three target language groups or could not be assigned to a supported target language.

## 5. Natural Language Processing

### 5.1. Language Detection

The `langdetect` Python library was used to identify the language of comments.

Language labels were used for comparative analysis, not to infer nationality, ethnicity, or geographic location.

### 5.2. Sentiment Classification

The principal sentiment model was:

`Horizon-Labs/multilingual-sentiment-base`

The model was loaded using Hugging Face Transformers and PyTorch.

Each supported comment was assigned one of three sentiment categories:

- Negative
- Neutral
- Positive

The model also produced confidence information used in subsequent sensitivity analysis.

### 5.3. Computational Environment

The analytical workflow was implemented in Python.

The main tools included:

- Python
- pandas
- NumPy
- PyTorch
- Hugging Face Transformers
- Matplotlib
- YouTube Data API v3
- Jupyter Notebook

Where available, Apple's Metal Performance Shaders (MPS) backend was used for inference on Apple Silicon hardware. CPU execution was available as a fallback.

### 5.4. Model Validation

An exploratory validation exercise examined 90 comments, with 30 comments selected from each target language.

Reference labels were initially suggested with AI assistance and subsequently reviewed and approved by the researcher.

The resulting agreement metrics were:

| Language | Accuracy | Macro F1 |
|---|---:|---:|
| English | 80.0% | 0.766 |
| Persian | 56.7% | 0.493 |
| Arabic | 70.0% | 0.644 |

These results are exploratory diagnostic indicators, not definitive estimates of model performance. The reference labels were not produced through an independent human-annotation process.

The lower Persian-language performance is an important limitation when interpreting cross-language comparisons.

### 5.5. Sentiment and Political Stance

Sentiment classification measures emotional tone rather than political position.

Experimental multilingual stance-classification models were investigated. However, systematic classification patterns made their outputs insufficiently reliable for the main findings.

Consequently, stance predictions were excluded from the principal analysis.

## 6. Statistical Analysis

The project combines descriptive, comparative, temporal, and correlational methods.

### 6.1. Overall Sentiment Distribution

The proportions of negative, neutral, and positive comments were calculated for the core analytical sample.

### 6.2. Language-Based Comparison

Sentiment distributions were compared across English-, Persian-, and Arabic-language comments.

These comparisons describe linguistic groups and do not establish differences between national populations.

### 6.3. Temporal Analysis

Comment publication timestamps were used to construct temporal aggregates.

Monthly and weekly groupings were used to examine changes in sentiment over the research period.

The temporal analysis is descriptive and does not independently establish the causes of observed changes.

### 6.4. Confidence Sensitivity Analysis

The study examined whether sentiment distributions changed when predictions below a specified confidence threshold were excluded.

A maximum-softmax confidence threshold of 0.70 was used for the high-confidence sensitivity analysis.

This threshold is operational rather than a calibrated probability threshold.

### 6.5. Alternative Aggregation Methods

Three aggregation approaches were compared:

1. Comment-weighted aggregation.
2. Video-weighted aggregation.
3. Channel-weighted aggregation.

For channel-weighted aggregation, sentiment distributions were calculated separately for each channel and then averaged, giving each channel equal weight.

Comparing these methods helps assess whether the findings are sensitive to differences in comment volume across videos and channels.

### 6.6. Geopolitical Event Analysis

Selected geopolitical developments were compared with the temporal distribution of sentiment.

The analysis examined whether weeks containing recorded events displayed different sentiment patterns from weeks without recorded events.

These comparisons are exploratory and should not be interpreted as causal estimates.

### 6.7. Economic Indicator Analysis

The project examined weekly sentiment associations with selected economic indicators, including:

- Brent crude oil prices.
- The broad U.S. dollar index.
- The CBOE Volatility Index (VIX).

Spearman rank correlation was used to examine monotonic associations.

Multiple-testing considerations were addressed using the Holm correction where applicable.

Sensitivity analysis excluded low-volume weeks to assess the stability of observed associations.

Correlation does not establish causation, and the relatively small number of weekly observations limits statistical inference.

## 7. Main Empirical Findings

The core analytical dataset contained 13,904 classified comments.

The overall sentiment distribution was:

| Sentiment | Comments | Percentage |
|---|---:|---:|
| Negative | 8,290 | 59.62% |
| Positive | 3,315 | 23.84% |
| Neutral | 2,299 | 16.53% |
| Total | 13,904 | 100% |

Negative sentiment varied across language groups:

| Language | Negative sentiment |
|---|---:|
| English | 64.40% |
| Persian | 59.60% |
| Arabic | 50.89% |

The later-reaction sample contained 5,054 comments, with a negative sentiment share of 64.52%.

The high-confidence sensitivity analysis, using predictions with a maximum softmax score of at least 0.70, produced a negative sentiment share of 65.16%. This threshold was used to examine the stability of the results and should not be interpreted as a calibrated probability of prediction correctness.

The economic analysis identified an initial negative association between Brent crude oil prices and negative sentiment. However, this association was no longer statistically significant after excluding weeks with fewer than 100 comments. The event comparison also did not demonstrate a substantial descriptive difference between weeks with and without recorded events.

Overall, language group and temporal variation showed the clearest descriptive differences in the observed sentiment patterns. However, the findings do not establish that either dimension independently caused changes in sentiment. The available evidence also does not establish a robust independent economic or event-driven explanation.

Detailed findings, statistical tables, figures, and interpretations are provided in:

`reports/research_report.md`

## 8. Internet Connectivity and Persian-Language Discourse

The research period coincided with severe internet connectivity disruptions affecting Iran.

The project examined Persian-language comment patterns across two connectivity periods:

- Near-total disruption period.
- Partial restoration period.

The analysis identified substantial differences in the proportion of Persian-language comments within the collected sample. Persian-language comments accounted for 285 observations during the near-total disruption period and 4,111 during the partial restoration period.

However, language alone cannot establish the geographical location of commenters. The findings therefore describe changes in observable Persian-language participation rather than verified changes in participation by residents of Iran.

The connectivity analysis is contextual and descriptive. It does not establish a causal relationship between internet restrictions and changes in online participation or sentiment.

## 9. Limitations

The main limitations of the research include:

- YouTube commenters are not representative of global public opinion.
- Video and channel selection may introduce sampling bias.
- The five-page API retrieval cap and newest-first ordering may underrepresent older comments.
- Only top-level comments were systematically collected; replies were not comprehensively included.
- Geographic and demographic information about commenters is unavailable or unverified.
- Language cannot be used as a substitute for nationality, residence, or political identity.
- Automated sentiment classification may produce language-specific errors.
- The validation sample consisted of 90 AI-assisted, researcher-approved labels and was not an independent human-annotated gold standard.
- Sentiment classification does not establish political stance or ideological position.
- Economic and event comparisons are exploratory and do not demonstrate causality.
- The limited number of weekly observations constrains statistical inference.
- The observed associations may be affected by changes in the composition and volume of collected comments over time.

These limitations should be considered when interpreting the findings and are discussed in greater detail in the research report.

## 10. Repository Structure

The project repository is organized into the following main directories and files:

```text
iran-us-public-opinion-analytics/
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
├── docs/
│   └── PROJECT_DOCUMENTATION.md
├── notebooks/
├── outputs/
│   ├── figures/
│   └── reports/
├── reports/
│   ├── research_report.md
│   ├── final_findings_summary.csv
│   ├── brent_sentiment_comparison.png
│   └── monthly_sentiment_events.png
├── src/
│   ├── analysis/
│   └── visualization/
├── .gitignore
├── README.md
└── requirements.txt
```

The `data/` directory contains the collected, intermediate, and processed datasets. The `notebooks/` directory contains supporting research and experimentation workflows. The `src/` directory contains the main analytical and visualization modules.

The `outputs/` directory stores the principal generated figures and supplementary analytical outputs. The `reports/` directory contains the main research report and additional summary materials.

Raw data, comment-level records containing potentially sensitive information, and API credentials should not be published in the public repository unless their distribution is explicitly permitted and appropriate privacy considerations have been addressed.

## 11. Reproducibility and Execution

### 11.1. Environment Setup

Create and activate a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

The project was developed and executed in a local Python environment. On Apple Silicon systems, PyTorch can use the Metal Performance Shaders (MPS) backend when available.

### 11.2. API Configuration

Create a `.env` file in the project root:

```text
YOUTUBE_API_KEY=your_api_key_here
```

The API key must remain private and must not be committed to version control.

YouTube Data API access requires an appropriately configured Google Cloud project and is subject to the applicable API quota and usage policies.

### 11.3. Analytical Execution

The main analytical script is:

`src/analysis/run_analysis.py`

From the project root, execute:

```bash
python -m src.analysis.run_analysis
```

This script loads the existing processed sentiment predictions, separates the principal observation period from later reactions, generates analytical summaries, performs event-related aggregation, and produces the principal visualizations.

It does not independently repeat the original video discovery, comment collection, language detection, or sentiment inference stages.

The notebooks in `notebooks/` contain supporting data exploration, source feasibility assessment, and API experimentation workflows. The complete research workflow therefore includes both notebook-based preparation and the modular analytical scripts.

### 11.4. Output Locations

Important project outputs are stored in the following locations:

- `data/raw/` — collected source data, including video and comment collection files.
- `data/interim/` — intermediate datasets, analytical summaries, validation results, and supporting tables generated during the research workflow.
- `data/processed/` — processed comment records, sentiment predictions, and derived analytical datasets.
- `outputs/figures/` — principal figures generated by the analytical and visualization scripts.
- `outputs/reports/` — supplementary analytical outputs and supporting reports.
- `reports/` — the main research report, summary tables, and additional research figures.

The exact availability of individual outputs depends on the files generated and retained in the local project environment.

## 12. AI Infrastructure and Cost Considerations

The project used a locally executed multilingual transformer model through Hugging Face Transformers and PyTorch rather than sending every comment to a paid commercial large language model API.

The sentiment classification stage used the `Horizon-Labs/multilingual-sentiment-base` model. Running inference locally avoided per-comment commercial inference charges and allowed the researcher to retain direct control over the processing workflow.

The principal computational requirements were local memory, model loading, and inference time. The project used Apple Silicon hardware with the MPS backend where available.

YouTube Data API access required an appropriately configured Google API project and remained subject to the applicable quota and usage policies.

No verified monetary cost total or formal benchmarking of processing speed is claimed in this documentation.

## 13. Reusability and Future Development

The project includes modular analysis and visualization components that can serve as a foundation for similar social-media research projects.

Key modules include:

- `src/analysis/sentiment.py`
- `src/analysis/events.py`
- `src/analysis/run_analysis.py`
- `src/visualization/charts.py`

These modules provide reusable functionality for sentiment distribution analysis, language-based comparisons, temporal analysis, event-related aggregation, and visualization.

However, the current implementation remains tailored to the Iran–US conflict. Full topic-independent reuse would require configurable search terms, collection settings, event definitions, data-processing parameters, and reporting settings.

The project should therefore be understood as a partially reusable analytical architecture rather than a fully general-purpose, topic-independent pipeline.

Potential future developments include expanding the number of platforms and languages, improving independent human validation, introducing more robust stance classification, and extending the analysis to additional contextual and economic indicators.

## 14. Research Integrity and Interpretation

All conclusions should be interpreted within the limits of the collected YouTube sample and the methodological choices described in this documentation and the accompanying research report.

The study measures expressed sentiment in selected online discussions. It does not measure the attitudes of all Iranian, American, or global citizens.

The research does not establish causal effects of political events, economic indicators, or internet restrictions. Observed correlations and temporal differences should be interpreted as descriptive or exploratory findings rather than evidence of direct causal relationships.

The distinction between observable online discourse, emotional sentiment, political stance, and broader public opinion is maintained throughout the analysis.

The findings should therefore be understood as an empirical examination of multilingual YouTube discourse during the specified observation period, not as a representative measurement of public opinion.

---

**Primary analytical report:** `reports/research_report.md`
**Main execution script:** `src/analysis/run_analysis.py`
**Dependencies:** `requirements.txt`
