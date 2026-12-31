حتماً. این نسخه را مبنای جایگزینی قرار بده. گزارش را از ابتدا تا انتها یکدست کرده‌ام و اعداد اصلی را حفظ کرده‌ام. یک اصلاح مهم هم در بخش اقتصادی اعمال می‌کنم: مقدار تعدیل‌شده‌ی Pearson را بدون تأیید خروجی محاسباتی تکرار نمی‌کنم؛ چون گزارش باید بین مقدار خام و مقدار تعدیل‌شده‌ی آزمون‌ها تمایز روشنی داشته باشد.

متن را در سه بخش پیوسته می‌فرستم تا بتوانی بدون حذف یا جابه‌جایی، در فایل `reports/research_report.md` جایگزین کنی.

# **Changing Expressed Sentiment in YouTube Discourse on the Iran–United States Conflict**

## **A Comparative Analysis of Persian-, English-, and Arabic-Language Comments, February–August 2026**

**Research Report**

**Research period:** 28 February – 21 August 2026\
**Data source:** YouTube\
**Languages:** English, Persian, and Arabic

## **Abstract**

This study examines patterns and changes in expressed sentiment in multilingual YouTube discussions associated with the Iran–United States conflict between 28 February and 21 August 2026. Using data collected through the official YouTube Data API v3, the study analyses 18,958 classified top-level comments written in English, Persian, and Arabic. Of these, 13,904 comments fall within the principal observation period, while 5,054 comments posted after that period are examined separately as subsequent reactions.

A multilingual transformer-based model was used to classify comments as negative, neutral, or positive. The analysis combines descriptive statistics, comparisons across language groups, monthly trends, confidence-threshold sensitivity analysis, alternative aggregation methods, comparisons involving selected geopolitical events, and exploratory correlations with economic indicators.

Negative sentiment accounted for 59.62% of classified comments during the principal period. The proportion varied across language groups: 64.40% in English, 59.60% in Persian, and 50.89% in Arabic. Monthly patterns also varied, with the highest negative sentiment share among months with substantial observations occurring in July 2026 (64.13%). The supplementary post-period sample exhibited a higher negative sentiment share (64.52%) than the principal-period sample.

The analysis of selected geopolitical events found no higher negative sentiment share in weeks containing recorded events than in weeks without them. The economic analysis identified an initial negative association between Brent crude oil prices and negative sentiment. However, this association weakened and was no longer statistically significant after low-volume weeks were excluded. The broad trade-weighted US dollar index and the VIX did not show statistically significant associations with negative sentiment.

The findings describe sentiment expressed in a selected sample of YouTube comments. They do not measure national public opinion, political alignment, or support for either party to the conflict. They should be interpreted in light of platform-specific selection effects, API collection constraints, uncertainty in automated multilingual classification, and the absence of verified demographic and geographic information. The study is exploratory and descriptive: it identifies patterns and associations in sampled online discourse but does not establish causal relationships.

## **1. Introduction**

The relationship between Iran and the United States has remained a consequential source of geopolitical tension in the Middle East. Its implications extend beyond bilateral diplomacy, shaping regional security dynamics, international economic conditions, energy markets, and debates concerning sovereignty, military intervention, and regional order. Periods of heightened confrontation therefore generate political and diplomatic responses as well as extensive public discussion across digital communication platforms.

Social media platforms have become important spaces in which individuals express reactions to international conflicts, interpret political developments, and engage with competing narratives. Unlike conventional opinion surveys, which rely on structured questions and defined sampling procedures, social media data provide access to naturally occurring expressions in online environments. These expressions can offer insights into how users discuss and emotionally respond to geopolitical developments. However, they cannot be treated as direct measurements of population-wide public opinion.

YouTube is particularly relevant to this research because its comment sections allow users to respond to news coverage, political commentary, and other conflict-related content. Discussions associated with the Iran–United States conflict take place across multiple linguistic communities on the platform. English-, Persian-, and Arabic-language comments provide an opportunity to examine how expressed sentiment varies across different language environments within a shared geopolitical context.

A multilingual approach is valuable because political and conflict-related discussions are not confined to a single language. Nevertheless, linguistic categories should not be equated with national identities. Persian-language comments, for example, do not necessarily originate from Iranian nationals or residents of Iran. Similarly, Arabic- and English-language comments cannot automatically be attributed to particular countries or political communities. This study therefore uses language as an analytical category rather than as a proxy for nationality, ethnicity, or geographic location.

The research focuses on the period from 28 February to 21 August 2026. It examines the distribution and temporal development of sentiment expressed in sampled YouTube comments, comparing English-, Persian-, and Arabic-language discourse. It also explores whether sentiment patterns coincide with selected geopolitical events and external economic indicators.

The central objective is descriptive and comparative rather than predictive or causal. The study does not seek to determine whether users support Iran or the United States, nor does it attempt to establish the political orientation of individual commenters. Instead, it investigates the emotional polarity expressed in comments associated with conflict-related discussions and classified as negative, neutral, or positive.

By combining multilingual natural language processing with temporal and comparative analysis, this research contributes to the computational study of international conflict discourse. It also demonstrates a reproducible approach to analysing platform-based political discussion using publicly accessible data and open-source analytical tools, while acknowledging the methodological limitations associated with automated classification and platform-dependent sampling.

## **2. Research Objectives and Questions**

The study pursues five objectives:

1. **Measure expressed sentiment:** Identify the overall distribution of negative, neutral, and positive sentiment in sampled YouTube comments during the principal research period.
2. **Compare language groups:** Examine differences in sentiment distributions across English-, Persian-, and Arabic-language comments without treating language as a proxy for nationality or geographic location.
3. **Identify temporal patterns:** Analyse monthly changes in expressed sentiment and identify periods of notable variation.
4. **Explore contextual associations:** Examine whether selected geopolitical events and economic indicators coincide with changes in observed sentiment patterns.
5. **Assess analytical robustness:** Investigate how confidence thresholds and alternative aggregation approaches affect the interpretation of the findings.

These objectives are addressed through four overarching research questions:

1. How did expressed sentiment in sampled YouTube discussions associated with the Iran–United States conflict change over the observation period?
2. How did sentiment distributions differ across English-, Persian-, and Arabic-language comments?
3. To what extent did selected geopolitical events and economic indicators coincide with changes in observed sentiment?
4. Which examined dimensions showed the clearest descriptive differences or associations with sentiment patterns, and how robust were these findings to alternative analytical approaches?

The fourth question is addressed through descriptive comparisons and exploratory statistical analysis. The study does not estimate the independent causal effects of language, events, or economic indicators.

## **3. Scope and Analytical Boundaries**

The unit of analysis is the individual top-level YouTube comment. The study examines sentiment expressed in the text of these comments, not the political identity, nationality, ideological orientation, or underlying intentions of their authors.

The analysis is restricted to comments written in English, Persian, and Arabic that could be processed by the selected classification pipeline. Comments posted after 21 August 2026 are treated separately and are not included in the principal temporal analysis.

The dataset represents a sample of publicly accessible YouTube discussions associated with selected conflict-related videos. It is neither a random sample of YouTube users nor a representative sample of the populations of Iran, the United States, or the wider Middle East.

The study also distinguishes between sentiment and political stance. A negative comment does not necessarily indicate opposition to military action or support for the opposing party. Likewise, a positive comment does not necessarily indicate support for the conflict as a whole. The classification results therefore concern textual sentiment rather than political alignment.

These boundaries are essential to interpreting the findings appropriately. The results describe patterns within the collected dataset and should not be generalised beyond the platform and sampling framework without additional evidence.

## **4. Internet Shutdown and the Interpretation of Persian-Language Discourse**

An important contextual factor affecting the interpretation of this dataset is the disruption of internet connectivity in Iran during the research period.

According to Cloudflare Radar measurements, internet traffic originating from Iran fell to well below one per cent of previous levels on 28 February 2026, coinciding with the escalation of military hostilities. Signs of partial restoration emerged on 26 May, although broader access was not restored immediately. The United Nations Independent International Fact-Finding Mission on Iran further documented that the restrictions imposed on 28 February tightened an already existing nationwide internet shutdown that had begun in January 2026. Access remained highly uneven, with broader restoration only occurring in late May (Ohlsen & Zejnilovic, 2026; Independent International Fact-Finding Mission on the Islamic Republic of Iran, 2026).

The disruption did not necessarily mean that every individual inside Iran was completely disconnected. The United Nations report documented limited access for selected users, including individuals with authorised connectivity through so-called white SIM cards, as well as the use of alternative connectivity methods such as Starlink. Domestic digital infrastructure, including the National Information Network, also remained operational during much of the shutdown (Independent International Fact-Finding Mission on the Islamic Republic of Iran, 2026).

This context has important implications for interpreting the Persian-language component of the dataset. A total of 4,396 Persian-language comments were included in the principal analysis. Of these, 285 were posted during the period classified in this study as the near-total international internet shutdown, while 4,111 were posted during the subsequent partial-restoration period.

The presence of Persian-language comments during the shutdown does not establish that their authors were located inside Iran. They may have originated from Persian-speaking users outside the country, individuals with access to restricted or alternative connectivity, or other Persian-speaking communities. Since the dataset does not contain independently verified geographic information about commenters, their location cannot be reliably determined.

The linguistic classification used in this research must therefore be distinguished from geographic or national identification. Persian-language comments should not be interpreted as a direct representation of public opinion among residents of Iran. More broadly, the dataset does not permit reliable attribution of comments to users inside or outside the country.

The distribution of comments across the two connectivity periods illustrates this limitation. Persian-language comments represented approximately 10.0% of all classified comments during the near-total shutdown period, compared with approximately 37.2% during the partial-restoration period. This difference is consistent with the possibility that restrictions on international connectivity affected the composition of observable Persian-language discussion. However, it cannot independently establish the geographic origin of commenters or demonstrate that the internet shutdown was the sole cause of the change.

The comparison also revealed an increase in the proportion of negative sentiment across all three language groups between the two periods. Nevertheless, these differences should be interpreted descriptively. The periods differ in duration, comment volume, and potentially the composition of sampled videos and channels. Consequently, the observed changes cannot be attributed directly to internet restoration or to any single political or military development.

Rather than representing the views of people living in Iran, the Persian-language component should be understood as a sample of Persian-language discussion visible on YouTube under highly unusual and unequal conditions of internet access.

## **5. Data Sources and Collection Methodology**

### **5.1. Data Source Selection**

This study uses YouTube as its primary source of social media data. The platform was selected because it provides publicly accessible comment sections associated with news reports, political commentary, and other video content concerning international conflicts. These discussions offer an opportunity to examine how users express sentiment in relation to geopolitical developments across different linguistic environments.

Data were collected through the official YouTube Data API v3. The use of the official API provided a structured method of accessing publicly available video and comment information, avoiding reliance on unofficial scraping methods (Google, n.d.).

The selection of YouTube also reflects a practical consideration: the project was designed to be conducted without financial expenditure on data access. The YouTube Data API was therefore used within its available quota and access limitations.

### **5.2. Video Identification and Selection**

Videos were identified through five search queries related to the Iran–United States conflict. The search process targeted videos published between 28 February and 21 August 2026.

A total of 106 video candidates were identified through this process. These videos were selected because their content was relevant to the conflict and its associated political, military, and geopolitical developments.

The search procedure was not exhaustive. Each of the five queries was submitted without additional pagination, meaning that the resulting collection represents identified search-result candidates rather than a complete inventory of all relevant YouTube videos published during the period.

Accordingly, the dataset should be understood as a purposively identified sample of conflict-related YouTube content, not a comprehensive or random sample of the platform.

### **5.3. Comment Collection**

Comments were collected using the `commentThreads.list` endpoint of the YouTube Data API v3.

The collection procedure focused on top-level comments. Replies to comments were not systematically collected as part of the dataset and are therefore outside the scope of the present analysis.

A maximum of five pages of comment-thread results was retrieved for each video. Results were requested using the `time` ordering parameter, which returns the most recently published comments first.

This approach introduced an important sampling limitation: comments were not selected randomly, and the five-page retrieval limit meant that older comments were less likely to be included, particularly for videos with high comment volumes. Consequently, the collected comments should not be interpreted as a complete record of user responses to the selected videos.

One of the 106 identified videos had no retrievable top-level comments, while the remaining 105 videos contributed comments to the collection.

The resulting raw dataset contained 22,442 unique top-level comments.

### **5.4. Comment Publication Dates and Analytical Periods**

The collection strategy did not restrict comments to the publication period of the videos or to the principal research period. Instead, the publication timestamp of each retrieved comment was retained, allowing comments posted after the end of the main observation window to be identified separately.

This distinction is important because videos published during the conflict period may continue to attract comments after the immediate events to which they relate. Restricting collection to comments posted before 21 August 2026 would have prevented the study from examining these later reactions.

For the principal analysis, the observation window was defined as:

- **Start date:** 28 February 2026
- **End date:** 21 August 2026

Comments published after 21 August 2026 were retained as a separate analytical group rather than included in the principal temporal analysis.

The classified dataset contained 18,958 comments across the three target languages. Of these, 13,904 were published within the principal research period, while 5,054 were published after its conclusion.

The distinction between the raw collection and the classified analytical dataset is maintained throughout the report. The difference between the 22,442 collected comments and the 18,958 comments included in the three-language sentiment dataset reflects the subsequent processing and analytical inclusion stages.

### **5.5. Data Structure and Preparation**

The collected data were stored in raw JSON format before being processed into structured analytical files. This separation preserved the original API responses and enabled subsequent processing without requiring the collection procedure to be repeated.

The data preparation stage organised the retrieved information into a consistent tabular structure. Comment publication timestamps, language classifications, sentiment predictions, and relevant video identifiers were retained for subsequent analysis.

The processed dataset was then used to distinguish the principal observation period from later reactions and to conduct comparisons across the three language groups.

The preservation of comment-level timestamps also enabled temporal aggregation at daily, weekly, and monthly levels. These time-based structures were subsequently used to examine changes in sentiment distribution and to compare observed patterns with selected geopolitical events and external economic indicators.

### **5.6. Sampling Considerations**

Several limitations should be considered when interpreting the collected data.

First, the initial video identification process relied on five search queries and did not exhaustively retrieve all potentially relevant videos. The resulting sample may therefore reflect the search terms and the platform's search-result selection mechanisms.

Second, the maximum retrieval limit of five pages per video, combined with newest-first ordering, introduced a temporal selection bias. The dataset is more likely to contain recently published comments than older comments on videos with high comment volumes.

Third, the analysis focuses on top-level comments and does not systematically incorporate replies. Conversational exchanges and interactions between commenters are therefore not fully represented.

Fourth, the number of comments contributed by each video and channel varies. Some videos may consequently contribute disproportionately to the overall results. To address this issue, the study examines alternative aggregation approaches, including comment-, video-, and channel-level weighting.

Finally, the collected comments represent observable activity within a selected set of YouTube videos. They should not be interpreted as a representative sample of all YouTube users, internet users, or the populations of any particular country.

Taken together, these considerations define the empirical scope of the research: an analysis of sampled, publicly accessible, multilingual YouTube comments associated with the Iran–United States conflict, rather than a population-level measurement of public opinion.

## **6. Sentiment Classification and Natural Language Processing Methodology**

### **6.1. Multilingual Sentiment Classification**

To analyse expressed sentiment across English-, Persian-, and Arabic-language comments, the study employed a multilingual transformer-based sentiment classification model.

The selected model was `Horizon-Labs/multilingual-sentiment-base`, accessed through the Hugging Face Transformers library. It was selected to support a unified classification framework across the three languages, avoiding the need to apply separate language-specific models and subsequently reconcile their outputs (Horizon-Labs, n.d.).

The model was loaded using the `AutoTokenizer` and `AutoModelForSequenceClassification` interfaces. Its classification output was used to assign each comment to one of three sentiment categories:

- **Negative**
- **Neutral**
- **Positive**

These categories represent the polarity expressed in the comment text. They do not indicate whether the author supports Iran, the United States, or any particular political or military position.

### **6.2. Model Inference and Computational Environment**

The classification pipeline was implemented in Python using PyTorch and Hugging Face Transformers.

The model was loaded in evaluation mode using `model.eval()`. Where available, Apple's Metal Performance Shaders (MPS) backend was used to accelerate inference on Apple Silicon hardware; otherwise, the pipeline could fall back to CPU execution.

Comments were tokenised with padding and truncation enabled. The maximum input sequence length was set to 512 tokens.

Inference was performed in batches of 16 comments. To reduce computational overhead and prevent unnecessary gradient calculations, predictions were generated within a `torch.no_grad()` context.

The model produced classification scores for each sentiment category. These scores were converted into a probability distribution using the softmax function. The category with the highest resulting score was assigned as the predicted sentiment label.

The maximum softmax score was also retained as a confidence-related measure for each prediction.

### **6.3. Confidence Scores and Sensitivity Analysis**

The maximum softmax score was used as an operational indicator of prediction confidence. A threshold of 0.70 was applied in a supplementary sensitivity analysis to examine how the distribution of sentiment labels changed when lower-scoring predictions were excluded.

This threshold was not treated as a statistically calibrated probability of correctness. In particular, a model score of 0.70 should not be interpreted as evidence that a prediction has a 70% probability of being correct.

The purpose of the threshold analysis was instead to examine the stability of the overall sentiment distribution under a more restrictive selection of model predictions.

Of the 13,904 comments in the principal observation period, 9,773 met or exceeded the 0.70 threshold.

Negative sentiment accounted for 59.62% of all classified comments, compared with 65.16% among the high-confidence subset. Neutral sentiment decreased from 16.53% to 10.31%, while positive sentiment changed from 23.84% to 24.53%.

This difference indicates that the aggregate sentiment distribution is sensitive to the inclusion of lower-scoring predictions. Accordingly, the full dataset remains the basis of the principal findings, while the threshold-based results are reported as a supplementary sensitivity check.

### **6.4. Language-Specific Classification Results**

The multilingual model was applied to the three language groups within a unified analytical framework.

The principal dataset contained:

- 6,152 English-language comments;
- 4,396 Persian-language comments;
- 3,356 Arabic-language comments.

The use of a shared model architecture provides methodological consistency across the language groups. However, it does not guarantee equivalent classification performance across languages, particularly where linguistic structures, informal expressions, dialects, or context-dependent meanings differ.

For this reason, differences between language groups are interpreted as observed differences in model-classified sentiment rather than definitive evidence of differences in underlying public attitudes.

### **6.5. Validation Procedure and Its Limitations**

An exploratory validation exercise was conducted using a sample of 90 comments, comprising 30 comments from each language group.

The sample was selected using a fixed random seed (`random_state=42`) to support reproducibility. Each comment was assigned a sentiment label through an AI-assisted review process. The suggested labels were subsequently reviewed and approved by the researcher.

The approved reference sample contained:

| Language  | Negative | Neutral | Positive | Total  |
| --------- | -------- | ------- | -------- | ------ |
| Arabic    | 15       | 5       | 10       | 30     |
| English   | 17       | 5       | 8        | 30     |
| Persian   | 18       | 1       | 11       | 30     |
| **Total** | **50**   | **11**  | **29**   | **90** |

The researcher's review did not alter any of the assistant-suggested labels. Model predictions were then compared with the reviewed reference labels, producing the following exploratory agreement metrics:

| Language | Accuracy | Macro F1-score |
| -------- | -------- | -------------- |
| English  | 80.0%    | 0.766          |
| Persian  | 56.7%    | 0.493          |
| Arabic   | 70.0%    | 0.644          |

These results indicate differences in agreement between model predictions and the reviewed reference labels across the three languages. The lowest observed agreement was for Persian, followed by Arabic, while English showed the highest agreement.

However, these figures should not be interpreted as definitive estimates of model performance. The reference labels were generated through an AI-assisted process and subsequently approved by the researcher. They therefore do not constitute an independent human-annotated gold standard. The process may also introduce circularity if the suggested labels reflect classification patterns similar to those of the model being evaluated.

Furthermore, the sample contained only 30 comments per language, limiting the precision and generalisability of the results.

The reported accuracy and macro F1-scores are consequently treated as exploratory diagnostic indicators of agreement with the reviewed labels, not conclusive measures of the model's ability to classify all comments accurately.

A more rigorous validation design would require a larger independently annotated sample, preferably with multiple annotators proficient in the relevant languages, followed by an assessment of inter-annotator agreement and comparison with model predictions.

### **6.6. Exploratory Stance Classification**

In addition to sentiment analysis, exploratory attempts were made to identify whether comments expressed support for or opposition to particular actors or positions in the conflict.

However, initial experiments with multilingual zero-shot stance classification produced systematic patterns that were not sufficiently reliable for substantive interpretation.

In particular, the outputs appeared to conflate general criticism, negative emotional language, and political opposition. This raised concerns about construct validity: a comment expressing anger or criticism does not necessarily indicate support for the opposing side.

For this reason, stance classification was excluded from the principal analytical results.

The final study therefore focuses on sentiment polarity rather than political alignment or support for either side of the conflict.

### **6.7. Interpretation of Sentiment Categories**

A central methodological distinction in this study is the difference between sentiment and political stance.

A negative comment may express anger about military escalation, civilian casualties, government policy, media coverage, or the conduct of any actor involved. A positive comment may express approval of a particular development without necessarily indicating broader political support. Neutral comments may include factual statements, questions, or expressions with limited detectable emotional polarity.

The classification categories should therefore be understood as indicators of textual sentiment, not direct measurements of political preference, ideological affiliation, or support for a particular country.

This distinction is maintained throughout the interpretation of the results.

## **7. Analytical Framework and Statistical Methods**

### **7.1. Overview of the Analytical Framework**

Following data collection, preprocessing, and multilingual sentiment classification, the study employed a descriptive and comparative analytical framework to examine patterns in expressed sentiment across the principal observation period.

The analysis was conducted at several levels:

1. Overall sentiment distribution across the principal-period dataset.
2. Comparative sentiment distributions across English-, Persian-, and Arabic-language comments.
3. Monthly changes in sentiment distribution.
4. Sensitivity analysis based on model confidence scores.
5. Alternative aggregation approaches at the comment, video, and channel levels.
6. Exploratory comparisons between sentiment patterns and selected geopolitical events.
7. Exploratory examination of associations between sentiment patterns and external economic indicators.

The primary analytical unit was the individual top-level comment. Aggregated results were calculated from comment-level sentiment predictions unless otherwise specified.

### **7.2. Sentiment Distribution**

The overall distribution of sentiment was calculated by dividing the number of comments assigned to each sentiment category by the total number of classified comments in the relevant analytical group.

For each sentiment category \\(s\\), the percentage was calculated as:

\\[ P_s = \frac{N_s}{N} \times 100 \\]

Where:

- \\(P_s\\) represents the percentage of comments assigned to sentiment category \\(s\\);
- \\(N_s\\) represents the number of comments assigned to that category;
- \\(N\\) represents the total number of classified comments in the analytical group.

The same calculation was applied to the full principal-period dataset and to each individual language group.

This approach provides a descriptive measure of the relative prevalence of negative, neutral, and positive sentiment within the collected comments.

### **7.3. Comparative Analysis Across Languages**

To examine differences between language groups, sentiment distributions were calculated separately for English-, Persian-, and Arabic-language comments.

For each language group, the analysis measured:

- Total number of classified comments;
- Number and percentage of negative comments;
- Number and percentage of neutral comments;
- Number and percentage of positive comments.

The comparison was designed to identify differences in the composition of expressed sentiment across language groups.

Because the three groups differ in sample size and may also differ in video and channel composition, the results are interpreted descriptively. A higher proportion of negative comments in one language group does not necessarily indicate that its broader linguistic or national population holds more negative attitudes toward the conflict.

### **7.4. Temporal Analysis**

To investigate how expressed sentiment changed over the observation period, comments were aggregated by publication date and calendar month.

Monthly sentiment percentages were calculated using the same distribution formula described above. Monthly comment volumes were also retained to distinguish changes in sentiment proportions from changes in the number of observations.

The temporal analysis was designed to identify:

- Periods of relatively high or low negative sentiment;
- Changes in positive and neutral sentiment;
- Differences between monthly comment volumes;
- Potential short-term fluctuations and longer-term patterns.

Monthly observations were not treated as statistically independent measurements of public opinion. They represent aggregated patterns within the collected platform sample.

Particular caution was applied to months with relatively small numbers of observations, since percentages calculated from small samples can fluctuate substantially.

### **7.5. Confidence-Based Sensitivity Analysis**

To examine the sensitivity of the findings to model confidence, the principal-period dataset was analysed both in its entirety and after applying a minimum maximum-softmax-score threshold of 0.70.

The negative, neutral, and positive sentiment distributions were compared between these two analytical samples.

This procedure was used to assess whether the inclusion of lower-confidence predictions materially affected the overall interpretation of sentiment patterns.

The threshold was operational rather than probabilistically calibrated. Accordingly, this analysis does not establish the correctness of predictions above or below the selected threshold.

### **7.6. Alternative Aggregation and Weighting Approaches**

Since videos and channels contributed different numbers of comments to the dataset, the study examined whether the overall results were sensitive to the level at which observations were aggregated.

Three approaches were considered:

**Comment-weighted aggregation:** Each comment contributed equally to the overall sentiment distribution. Videos and channels with larger comment volumes consequently had greater influence on the aggregate result.

**Video-weighted aggregation:** Sentiment distributions were first calculated for individual videos and subsequently averaged across videos, reducing the influence of videos with exceptionally large comment volumes.

**Channel-weighted aggregation:** Sentiment distributions were first calculated separately for each channel and then averaged across channels, giving each channel equal weight regardless of its total number of collected comments. This approach reduces the influence of channels contributing disproportionately large volumes of comments.

Comparing these approaches provides an indication of whether the principal findings depend heavily on a relatively small number of highly active videos or channels.

These alternative estimates are treated as robustness checks rather than interchangeable measurements. Each represents a different way of summarising the collected platform activity.

### **7.7. Geopolitical Event Analysis**

An event timeline containing 17 selected geopolitical developments was constructed to examine whether changes in expressed sentiment coincided with important developments in the conflict.

The events were assigned to their corresponding calendar dates. The analysis distinguished weeks containing at least one selected event from weeks without a recorded event. Negative sentiment proportions and comment volumes were compared between these groups.

This approach was intended to explore temporal associations between selected geopolitical developments and observed sentiment patterns.

It does not establish that an event caused a change in sentiment. Events may overlap, their effects may extend beyond the week in which they occurred, and the sampled videos may respond differently to individual developments. Furthermore, the event timeline represents a selected set of developments rather than an exhaustive chronology of the conflict.

### **7.8. Economic Indicator Analysis**

The study also explored potential associations between expressed sentiment and selected external economic indicators.

The indicators considered included:

- Brent crude oil prices;
- The broad trade-weighted US dollar index (FRED series: DTWEXBGS);
- The CBOE Volatility Index (VIX).

The analysis examined the relationship between weekly negative sentiment measures and the corresponding economic observations, using temporally aligned weekly data.

Spearman's rank correlation coefficient was used to assess monotonic associations without assuming a linear relationship between the variables. Pearson's correlation coefficient was also calculated as a supplementary measure of linear association.

The statistical significance of the observed associations was examined using p-values. Holm adjustment was applied across the six tests comprising three economic indicators and two correlation methods (Spearman and Pearson).

A supplementary sensitivity analysis excluded weekly observations with fewer than 100 comments to examine whether the observed associations were dependent on weeks with relatively few comments.

These analyses were exploratory. Economic indicators may be influenced by numerous global developments unrelated to the conflict, while sentiment patterns may be shaped by platform-specific and political factors. Correlations are therefore not interpreted as evidence of causal relationships.

### **7.9. Analytical Scope and Statistical Interpretation**

The analytical framework prioritised descriptive interpretation, transparency, and sensitivity analysis over causal inference.

The study does not claim to estimate population-level sentiment, identify the causal effects of individual geopolitical events, or establish the political preferences of commenters.

The statistical results describe patterns observed within the collected YouTube sample and should be interpreted in light of the sampling limitations, language-classification uncertainty, and potential dependence between comments posted under the same videos or channels.

The analysis of comment volumes and alternative aggregation levels provides limited information about participation and the concentration of observed activity. However, comment counts should not be treated as a complete measure of user engagement: the study does not establish the full range of audience interactions, such as views, likes, or all reply activity.

Where associations or differences are identified, they are presented as empirical patterns requiring further investigation rather than definitive explanations of public attitudes or political behaviour.

## **8. Empirical Findings**

### **8.1. Overview of the Analytical Dataset**

The final sentiment analysis dataset contained 18,958 classified YouTube comments across English, Persian, and Arabic. Of these, 13,904 comments fell within the principal observation period (28 February–21 August 2026), while 5,054 comments were posted after the end of the principal period and were retained for a supplementary analysis of later reactions.

The principal-period dataset forms the basis of the findings presented in this section.

The analysis identified negative sentiment as the most prevalent category, followed by positive and neutral sentiment. However, the distribution varied across languages and over time.

### **8.2. Overall Sentiment Distribution**

Negative sentiment accounted for 59.62% of all classified comments in the principal-period dataset. Positive sentiment represented 23.84%, while neutral sentiment accounted for 16.53%.

| Sentiment | Number of comments | Percentage |
| --------- | ------------------ | ---------- |
| Negative  | 8,290              | 59.62%     |
| Positive  | 3,315              | 23.84%     |
| Neutral   | 2,299              | 16.53%     |
| **Total** | **13,904**         | **100%**   |

The results indicate that negative sentiment was substantially more prevalent than either positive or neutral sentiment in the collected comments.

This finding should not be interpreted as evidence that 59.62% of the wider population opposed the conflict or held a particular political position. Rather, it describes the distribution of sentiment expressed in the sampled YouTube comments.

**Figure 1. Overall Sentiment Distribution**

*Insert `outputs/figures/overall_sentiment.png` here.*

### **8.3. Sentiment Differences Across Language Groups**

The comparative analysis identified differences in sentiment distribution across the three language groups.

| Language | Comments | Negative | Positive | Neutral |
| -------- | -------- | -------- | -------- | ------- |
| Arabic   | 3,356    | 50.89%   | 32.75%   | 16.36%  |
| English  | 6,152    | 64.40%   | 18.09%   | 17.51%  |
| Persian  | 4,396    | 59.60%   | 25.09%   | 15.31%  |

English-language comments recorded the highest proportion of negative sentiment, at 64.40%. Persian-language comments followed at 59.60%, while Arabic-language comments had the lowest negative share, at 50.89%.

The proportion of positive sentiment was highest in Arabic-language comments, at 32.75%, compared with 25.09% in Persian and 18.09% in English.

These differences indicate that the sampled language-based segments of YouTube discourse did not exhibit identical patterns of expressed sentiment during the observation period.

However, language groups should not be treated as direct equivalents of national populations. In particular, Persian-language comments cannot automatically be attributed to people residing in Iran. The language of a comment does not establish the nationality, residence, or political identity of its author.

The observed differences should also be interpreted in light of the exploratory validation results, which indicate that agreement with reviewed reference labels varied across languages. In particular, the lower Persian agreement score warrants additional caution when comparing language-specific estimates.

**Figure 2. Sentiment Distribution by Language**

*Insert `outputs/figures/sentiment_by_language.png` here.*

### **8.4. Monthly Changes in Expressed Sentiment**

The monthly analysis revealed fluctuations in negative sentiment throughout the observation period.

| Month         | Total comments | Negative (%) | Neutral (%) | Positive (%) |
| ------------- | -------------- | ------------ | ----------- | ------------ |
| February 2026 | 10             | 60.00        | 20.00       | 20.00        |
| March 2026    | 1,794          | 54.24        | 19.29       | 26.48        |
| April 2026    | 755            | 52.72        | 23.18       | 24.11        |
| May 2026      | 499            | 48.90        | 20.64       | 30.46        |
| June 2026     | 1,546          | 52.13        | 19.02       | 28.85        |
| July 2026     | 6,608          | 64.13        | 14.74       | 21.13        |
| August 2026   | 2,692          | 60.36        | 15.04       | 24.59        |

Monthly sample sizes were highly uneven. July accounted for the largest share of observations, while February contained only ten comments. Consequently, monthly percentages should be interpreted descriptively rather than as equally reliable estimates of changes in sentiment over time.

Negative sentiment declined from 54.24% in March to 48.90% in May, before increasing to 52.13% in June and reaching 64.13% in July. In August, it remained relatively high at 60.36%.

July therefore represented the highest observed monthly proportion of negative sentiment among the months with substantial observations. It also recorded the largest monthly comment volume, with 6,608 comments.

February's percentage must be interpreted with particular caution because it was based on only ten comments. Such a small sample cannot provide a reliable indication of the broader sentiment pattern for that month.

Overall, the monthly results suggest that expressed sentiment was not static. The distribution of negative sentiment varied considerably across the observation period, although the descriptive analysis alone cannot identify the causes of these changes.

**Figure 3. Monthly Sentiment Distribution**

*Insert `outputs/figures/monthly_sentiment.png` here.*

### **8.5. Sentiment Among Comments Posted After the Principal Period**

A supplementary analysis examined 5,054 comments posted after 21 August 2026. These comments were not included in the principal-period calculations.

| Sentiment | Number of comments | Percentage |
| --------- | ------------------ | ---------- |
| Negative  | 3,261              | 64.52%     |
| Positive  | 931                | 18.42%     |
| Neutral   | 862                | 17.06%     |
| **Total** | **5,054**          | **100%**   |

Negative sentiment accounted for 64.52% of later comments, compared with 59.62% during the principal observation period.

This difference indicates that the supplementary sample contained a higher proportion of negative sentiment. However, it should not be interpreted as a direct measure of a continuous change in public attitudes after August. The later comments may reflect different videos, channels, developments, and patterns of audience participation.

The supplementary findings are therefore presented separately from the main temporal analysis.

### **8.6. Confidence-Based Sensitivity Analysis**

To examine the influence of model confidence on the overall findings, sentiment distributions were recalculated using only comments with a maximum model confidence score of at least 0.70.

The high-confidence subset contained 9,773 comments.

| Analytical sample             | Comments | Negative | Positive | Neutral |
| ----------------------------- | -------- | -------- | -------- | ------- |
| All principal-period comments | 13,904   | 59.62%   | 23.84%   | 16.53%  |
| Confidence ≥ 0.70             | 9,773    | 65.16%   | 24.53%   | 10.31%  |

The negative sentiment share increased by approximately 5.54 percentage points in the high-confidence subset.

This difference demonstrates that the overall sentiment distribution is sensitive to the inclusion of lower-confidence predictions. Nevertheless, the high-confidence subset retained the same broad pattern: negative sentiment remained the largest category.

The threshold should not be understood as a guarantee of prediction correctness. It provides a sensitivity check based on the model's confidence scores rather than an independently calibrated measure of accuracy.

**Figure 4. Confidence-Based Sensitivity Analysis**

*Insert `outputs/figures/confidence_sensitivity.png` here.*

### **8.7. Robustness Across Alternative Aggregation Levels**

The study also examined whether the overall negative sentiment estimate changed substantially when the data were aggregated at different levels.

| Aggregation approach | Negative sentiment |
| -------------------- | ------------------ |
| Comment-weighted     | 59.62%             |
| Video-weighted       | 59.32%             |
| Channel-weighted     | 58.05%             |

The three estimates were relatively close, with a difference of approximately 1.57 percentage points between the comment-weighted and channel-weighted results.

This similarity suggests that the overall prevalence of negative sentiment was not entirely driven by a small number of videos or channels with unusually large comment volumes.

Although the estimates are not identical, the consistency across aggregation approaches provides a useful robustness check for the principal finding. It does not, however, remove the broader selection biases associated with video discovery and comment collection.

### **8.8. Geopolitical Events and Sentiment Patterns**

The event analysis compared weeks containing at least one of the 17 selected geopolitical developments with weeks in which no selected event was recorded.

The event-week group contained 5,407 comments. Negative sentiment represented 59.02% of these comments, compared with 60.01% in weeks without a recorded event.

| Week category                    | Number of weeks | Comments   | Negative sentiment |
| -------------------------------- | --------------- | ---------- | ------------------ |
| Weeks containing selected events | 11              | 5,407      | 59.02%             |
| Weeks without recorded events    | 15              | 8,497      | 60.01%             |
| **Total**                        | **26**          | **13,904** | **59.62%**         |

The proportion of negative comments was broadly similar in weeks with and without recorded events. The difference was approximately one percentage point and did not indicate a substantial descriptive contrast between the two groups.

This result cautions against assuming that major geopolitical developments necessarily correspond to an immediate increase in negative sentiment within the sampled YouTube discussions.

However, it does not demonstrate that individual events had no influence. The analysis groups together different types of developments, does not isolate their individual effects, and cannot fully account for delayed reactions or overlapping events.

Accordingly, the event analysis is interpreted as an exploratory comparison rather than a causal assessment.

### **8.9. Economic Indicators and Sentiment Associations**

The exploratory economic analysis examined the relationship between sentiment patterns and three indicators: Brent crude oil prices, the broad trade-weighted US dollar index (FRED series: DTWEXBGS), and the VIX (U.S. Energy Information Administration, n.d.; Board of Governors of the Federal Reserve System, n.d.; Chicago Board Options Exchange, n.d.).

The main correlation analysis was based on 25 weekly observations with complete data for the relevant economic indicators.

| Indicator                            | Spearman's rho | Unadjusted p-value | Interpretation                                                                 |
| ------------------------------------ | -------------- | ------------------ | ------------------------------------------------------------------------------ |
| Brent crude oil price                | -0.5185        | 0.0079             | Negative association; statistically significant before sensitivity restriction |
| Broad trade-weighted US dollar index | +0.2031        | 0.3303             | Positive association; not statistically significant                            |
| VIX                                  | -0.3092        | 0.1325             | Negative association; not statistically significant                            |

The strongest observed association was between Brent crude oil prices and negative sentiment. The initial Spearman correlation was negative and statistically significant before the sensitivity restriction.

The initial Brent p-value was 0.0079. Following Holm adjustment across the six tests comprising three indicators and two correlation methods, the adjusted p-value was 0.0476. The association therefore remained just below the conventional 0.05 threshold after this multiple-testing correction.

However, the sensitivity analysis excluded weeks with fewer than 100 comments, reducing the sample from 25 to 21 weekly observations. Under this restriction, the Brent association weakened:

| Analysis                   | Spearman's rho | Unadjusted p-value | Weekly observations |
| -------------------------- | -------------- | ------------------ | ------------------- |
| Main Brent analysis        | -0.5185        | 0.0079             | 25                  |
| Brent sensitivity analysis | -0.3584        | 0.1106             | 21                  |

The sensitivity result was no longer statistically significant. This change suggests that the initial association was not sufficiently robust to the exclusion of low-volume weeks. The analysis therefore does not support a strong conclusion about a stable relationship between Brent crude oil prices and expressed sentiment.

The broad trade-weighted US dollar index showed a positive but statistically insignificant association with negative sentiment (rho = +0.2031, p = 0.3303). The VIX showed a negative but statistically insignificant association (rho = -0.3092, p = 0.1325).

Pearson correlations were also calculated as supplementary measures. The initial Brent Pearson correlation was -0.5115, with an unadjusted p-value of 0.0090. The corresponding sensitivity estimate was -0.3533, with an unadjusted p-value of 0.1162. These Pearson results provide a supplementary indication of the direction and strength of linear association; they do not alter the main interpretation of the sensitivity analysis.

Overall, the economic results should be treated as exploratory. They do not establish that economic developments caused changes in sentiment, nor do they rule out more complex relationships that would require a larger dataset and more detailed modelling.

### **8.10. Summary of the Main Empirical Findings and Comparative Assessment**

The empirical analysis produces six principal findings:

1. **Negative sentiment predominated:** 59.62% of classified comments during the principal period were assigned negative sentiment.
2. **Sentiment differed across language groups:** English-language comments had the highest negative sentiment share (64.40%), followed by Persian (59.60%) and Arabic (50.89%).
3. **Sentiment varied over time:** The negative sentiment share declined between March and May, before increasing in June and reaching its highest substantial monthly level in July.
4. **Later comments showed a higher negative share:** Negative sentiment represented 64.52% of the supplementary post-period sample, although differences in sample composition limit direct temporal interpretation.
5. **The overall finding was relatively consistent across aggregation approaches:** Comment-, video-, and channel-level estimates ranged from 58.05% to 59.62% negative sentiment.
6. **Event and economic associations were not conclusive:** Event weeks did not exhibit a higher negative sentiment share than other weeks, while the observed Brent oil association weakened and lost statistical significance in the sensitivity analysis.

Across the examined dimensions, language group and temporal context showed the clearest descriptive differences in sentiment patterns. The negative sentiment share differed by 13.51 percentage points between English- and Arabic-language comments. The monthly negative sentiment share ranged from 48.90% in May to 64.13% in July, excluding February because of its very small sample.

By comparison, the difference between weeks containing selected geopolitical events and weeks without recorded events was approximately one percentage point. The alternative aggregation estimates were also relatively close, ranging from 58.05% to 59.62% negative sentiment.

Although Brent crude oil prices initially showed a moderate negative association with negative sentiment, this relationship weakened and lost statistical significance in the low-volume sensitivity analysis. The dollar index and VIX did not demonstrate statistically significant associations.

The findings therefore suggest that language composition and temporal variation were the most visible dimensions of descriptive variation in the observed sentiment patterns. This is not evidence that language or time independently caused changes in sentiment. Differences in sample composition, video selection, channel characteristics, and model performance across languages may also have contributed to the observed patterns.

## **9. Discussion**

### **9.1. The Prevalence of Negative Sentiment in Online Conflict Discourse**

The principal finding of this study is the predominance of negative sentiment in the sampled YouTube discussions associated with the Iran–United States conflict. Nearly three-fifths of classified comments during the principal observation period were assigned negative sentiment.

This pattern suggests that discussions surrounding the conflict contained substantial expressions of criticism, concern, hostility, dissatisfaction, or other negatively framed reactions.

However, negative sentiment should not be equated with opposition to war in every instance. A negative comment may express anger toward a particular government, criticism of military conduct, concern about civilian casualties, hostility toward an opposing country, or dissatisfaction with diplomatic developments. Sentiment classification identifies the emotional orientation expressed in text; it does not independently establish the author's political position or underlying motivation.

Consequently, the predominance of negative sentiment should be understood as a feature of the language used in the sampled discussions rather than a direct measure of support for or opposition to the conflict.

### **9.2. Differences Between Persian-, English-, and Arabic-Language Discussions**

One of the most notable findings is the variation in sentiment distributions across the three language groups.

English-language comments exhibited the highest negative sentiment share, while Arabic-language comments had the lowest. Persian-language comments occupied an intermediate position.

These differences indicate that the sampled language-based segments of YouTube discourse were not homogeneous in their expressions of sentiment.

Several factors may contribute to this variation. These include differences in the videos attracting each language group, the geographical and political diversity of audiences, channel selection, news framing, and the political or cultural contexts in which comments are produced.

Nevertheless, the results do not establish that language itself explains these differences. Nor do they establish that the three language groups correspond to Iranian, Western, or Arab national populations.

The exploratory validation results also indicate that model agreement varied across languages. The relatively low Persian agreement score is particularly relevant when interpreting the Persian-language findings. The observed language differences may therefore reflect a combination of actual variation in textual expression, differences in sampled content, and differences in classification performance.

The comparison offers insight into differences between language-based segments of YouTube discourse, not a direct comparison of national public opinions.

### **9.3. Temporal Changes and the Dynamics of Conflict Discourse**

The monthly analysis demonstrates that negative sentiment fluctuated throughout the observation period.

The decline between March and May, followed by an increase in June and a particularly high level in July, suggests that the composition of expressed sentiment changed over time.

However, the observed fluctuations cannot be attributed to specific political or military developments without a more detailed causal research design.

Changes in the composition of videos, the channels represented in the sample, audience participation, and the volume of comments may also have influenced the monthly distributions.

The substantial comment volume recorded in July is particularly relevant. A larger number of comments provides a larger observed sample for that month, but it does not necessarily imply greater representativeness. Increased activity may reflect heightened attention to particular videos or developments rather than a general increase in public concern.

The temporal findings should therefore be interpreted as changes in the observed composition of online discourse.

### **9.4. Internet Restrictions and the Interpretation of Persian-Language Data**

The internet shutdown in Iran represents an important contextual factor in interpreting the dataset.

The study identified a substantial difference in the volume of collected Persian-language comments between the near-total shutdown period and the subsequent partial-restoration period. Persian comments represented approximately 10.0% of the classified sample during the first period, compared with approximately 37.2% during the second.

This difference highlights how restrictions on internet access may affect the visibility and availability of online discourse.

The findings also show that the negative sentiment share increased across all three language groups between these periods. Consequently, the observed change cannot be explained solely by the increased proportion of Persian-language comments in the later sample.

Nevertheless, the comparison does not establish that internet restoration caused the change in sentiment. The two periods differed in duration, geopolitical circumstances, video selection, channel composition, and other contextual factors.

Moreover, the shutdown should not be interpreted as evidence that all users inside Iran were completely disconnected throughout the entire period. Access conditions were unequal, and limited connectivity or alternative means of access may have remained available to some users.

Most importantly, the geographical origin of individual Persian-language comments cannot be established from language alone. Some may have originated from users inside Iran, while others may have come from Persian speakers living abroad. The available data do not allow these groups to be reliably separated.

The internet shutdown therefore introduces an important interpretive limitation: the observed Persian-language sample cannot be assumed to represent the experiences or attitudes of people residing inside Iran.

### **9.5. The Relationship Between Geopolitical Events and Online Sentiment**

The event analysis provides a cautious picture of the relationship between geopolitical developments and expressed sentiment.

Weeks containing selected geopolitical events did not exhibit a higher negative sentiment share than weeks without a recorded event. This finding challenges the assumption that the occurrence of major geopolitical developments necessarily corresponds to an immediate increase in negative sentiment across online discussions.

There are several possible explanations.

First, audiences may respond differently to different types of events. Military developments, diplomatic initiatives, ceasefire announcements, and economic disruptions may generate distinct emotional reactions.

Second, reactions may not occur immediately. Users may respond to an event after a delay, particularly when its implications become clearer.

Third, the sampled videos may not have covered every event equally. The observed sentiment distribution is therefore partly shaped by the platform content through which users encounter the conflict.

The event analysis does not establish that geopolitical developments are unrelated to sentiment. Rather, it indicates that the relationship cannot be adequately captured through a simple comparison of weeks with and without selected events.

### **9.6. Economic Context and the Limits of Correlational Evidence**

The exploratory economic analysis identified an initial negative association between Brent crude oil prices and negative sentiment. However, this association weakened and was no longer statistically significant after the sensitivity restriction.

This instability suggests that the observed relationship may be influenced by the number and distribution of comments across the analysed periods.

The absence of statistically significant associations for the broad trade-weighted US dollar index and VIX further indicates that the available evidence does not support a general conclusion that the selected economic indicators consistently tracked changes in expressed sentiment.

These results do not imply that economic developments are irrelevant to online reactions to the conflict. Instead, they demonstrate the difficulty of identifying reliable associations using a relatively limited number of temporally aggregated observations.

Future research could examine more detailed economic measures, distinguish between different types of geopolitical developments, and employ models that account for temporal dependence and other confounding factors.

### **9.7. Implications for Digital Research on Conflict and Public Opinion**

The findings have broader methodological implications for research using social media data to study international conflict.

First, multilingual analysis can reveal differences that may remain hidden in studies based on a single language. Examining English, Persian, and Arabic discussions together provides a more diverse picture of online discourse surrounding the conflict.

Second, the study demonstrates the importance of distinguishing between language and geographical identity. A language-based sample cannot automatically be interpreted as a national or territorial public.

Third, internet restrictions and unequal access should be considered when analysing online discourse from countries experiencing political instability or conflict. Changes in platform activity may reflect changes in connectivity and visibility as well as changes in users' willingness to express opinions.

Fourth, sentiment classification should be combined with contextual interpretation. Negative sentiment does not necessarily indicate opposition to military action, support for a particular political actor, or a consistent ideological position.

Finally, transparency about sampling, model uncertainty, and platform limitations is essential. Social media data can provide valuable evidence about expressed attitudes, but conclusions must remain proportional to what the data can actually establish.

### **9.8. Overall Interpretation**

Taken together, the findings suggest that YouTube discussions associated with the Iran–United States conflict were characterised by a substantial prevalence of negative sentiment, meaningful variation across language groups, and fluctuations over time.

The comparison also demonstrates that Persian-, English-, and Arabic-language discussions should not be treated as interchangeable representations of public opinion.

The internet shutdown further complicates the interpretation of Persian-language activity, particularly when attempting to draw conclusions about people residing inside Iran.

The central contribution of this study is therefore not a definitive measurement of national or international public opinion. Rather, it provides a structured empirical examination of how sentiment was expressed across selected multilingual YouTube discussions during a period of geopolitical tension.

## **10. Limitations and Future Research**

### **10.1. Platform and Sampling Limitations**

The findings of this study are subject to several limitations arising from the use of YouTube as the primary data source.

First, the dataset does not represent all online discussions concerning the Iran–United States conflict. It captures comments posted under a selected sample of publicly accessible YouTube videos and therefore reflects only a segment of the broader digital discourse.

Second, video discovery was conducted through a limited set of search queries using the YouTube Data API. The search process was not an exhaustive enumeration of all relevant videos published during the observation period. Consequently, relevant videos may have been omitted.

Third, comment collection was subject to a maximum retrieval limit of five pages per video. Comments were requested in newest-first order. This approach introduces a potential recency bias, as older comments under videos with high engagement may have been underrepresented.

Fourth, the analysis focused on top-level comments. Replies to comments were not comprehensively collected and therefore do not form part of the analytical dataset. This means that the study examines comment-level expressions rather than the full structure of conversations and interactions.

Finally, one of the 106 selected videos contained no retrievable comments. The final dataset therefore consisted of comments from 105 videos.

These limitations mean that the results should be interpreted as findings from a structured sample of YouTube discourse rather than a comprehensive representation of all relevant online discussions.

### **10.2. Geographic and Demographic Uncertainty**

A major limitation concerns the absence of reliable demographic and geographical information about individual commenters.

The YouTube comments analysed in this study do not provide sufficient information to determine the nationality, country of residence, age, or other demographic characteristics of their authors.

In particular, Persian-language comments cannot be assumed to originate from people living inside Iran. Persian-speaking users may reside in Iran, neighbouring countries, Europe, North America, or elsewhere.

Similarly, English- and Arabic-language comments cannot be assigned to particular national populations on the basis of language alone.

The study therefore uses language as an analytical category rather than a proxy for nationality or geographical identity.

This distinction is especially important when interpreting the findings in relation to Iranian public opinion. The dataset does not permit reliable identification of the attitudes of people living inside Iran as a distinct population.

### **10.3. Internet Shutdown and Unequal Connectivity**

The internet shutdown in Iran during the observation period introduces an additional limitation.

Restrictions on connectivity may have affected the ability of users inside Iran to access YouTube, participate in online discussions, or post comments consistently.

Although some forms of connectivity may have remained available to particular users, access conditions were not uniform. The dataset cannot identify which comments were posted through ordinary internet access, alternative connectivity arrangements, or from locations outside Iran.

The substantial difference in the volume of Persian-language comments between the near-total shutdown period and the subsequent partial-restoration period should therefore be interpreted in this context.

However, the study cannot isolate the independent effect of internet restrictions from other changes occurring during the conflict. Differences in video selection, audience participation, geopolitical developments, and platform activity may also have contributed to the observed patterns.

### **10.4. Limitations of Automated Sentiment Classification**

The study employed automated multilingual sentiment classification to analyse English-, Persian-, and Arabic-language comments.

Although this approach made it possible to process a relatively large dataset, automated classification is subject to errors. Sentiment expressed in social media comments is often difficult to interpret because of sarcasm, irony, political slogans, colloquial language, spelling variations, code-switching, and context-dependent expressions. These challenges may be particularly significant when analysing politically sensitive discussions across languages with different linguistic structures and cultural contexts.

An exploratory assessment was conducted using a sample of 90 comments, comprising 30 comments in each language. The reference labels were initially suggested with AI assistance and subsequently reviewed and approved by the researcher. As reported in Section 6.5, the resulting accuracy and macro F1-scores varied across the three language groups.

These results suggest differences in the model's agreement with the reviewed reference labels. However, they should not be interpreted as definitive estimates of classification performance. Because the reference labels were generated with AI assistance and subsequently approved by the researcher, they do not constitute a fully independent human-annotated benchmark. Furthermore, the small sample size limits the precision and generalisability of the results. The figures are therefore reported as exploratory diagnostic indicators of agreement with the reviewed labels, rather than conclusive measures of model accuracy.

The study also applied a confidence threshold of 0.70 as a sensitivity check. However, model confidence scores were not independently calibrated probabilities of correctness. A prediction above this threshold should not automatically be considered accurate.

Future research should employ larger, independently annotated validation samples for each language, preferably with multiple human annotators and an explicit procedure for resolving disagreements. It should also report class-specific precision and recall, alongside accuracy and macro F1-score, and consider human review of ambiguous or politically sensitive comments.

### **10.5. Sentiment and Political Stance Are Not Equivalent**

Another important limitation concerns the distinction between emotional sentiment and political position.

A negative sentiment classification does not necessarily indicate opposition to military action, hostility toward a particular country, or support for an opposing political actor.

For example, a comment criticising civilian casualties may be classified as negative without necessarily expressing opposition to the broader political objectives of a military campaign.

Likewise, a positive sentiment classification does not automatically indicate support for the conflict as a whole.

The study therefore focuses on expressed emotional orientation rather than attempting to infer users' complete political beliefs, ideological identities, or positions on specific policy questions.

Future research could combine sentiment analysis with carefully designed stance classification, topic modelling, and qualitative content analysis. Such approaches would help distinguish emotional reactions from political positions and identify the specific actors, policies, and developments receiving criticism or support.

### **10.6. Temporal and Causal Inference Limitations**

The temporal analysis identifies changes in sentiment proportions across months and supplementary periods. However, these patterns do not establish causal relationships between geopolitical developments and online reactions.

The event analysis was based on 17 selected developments and compared weeks containing recorded events with weeks without them. This descriptive approach cannot isolate the effects of individual events.

Similarly, the economic indicator analysis identified an initial association between Brent crude oil prices and negative sentiment, but this relationship weakened in the sensitivity analysis.

The limited number of temporally aggregated observations, possible confounding factors, and potential dependence between observations restrict the strength of statistical conclusions.

Future research could use more granular time-series methods, event-specific designs, interrupted time-series analysis where appropriate, and models that account for autocorrelation and changing sample composition.

Such methods would require stronger assumptions, more extensive data, and sufficient observations before causal interpretations could be justified.

### **10.7. Platform-Specific Bias and Participation**

YouTube users and comment sections do not constitute a random sample of the population.

Individuals who choose to comment may differ from those who watch videos without commenting. Furthermore, platform recommendation systems, video visibility, channel audiences, moderation practices, and the availability of comments may influence which expressions become observable.

The dataset may therefore overrepresent highly engaged users or particular political and media communities.

The study uses comment volume and alternative aggregation levels to examine some aspects of participation and concentration. However, comment counts alone do not capture all dimensions of user engagement. Without comprehensive measures of views, likes, replies, and individual user activity, the analysis cannot provide a complete account of audience interaction.

These platform-specific characteristics should be considered when interpreting the findings. The observed sentiment distribution reflects the comments available through the selected videos and collection procedure, not the distribution of attitudes across all users or the wider population.

### **10.8. Directions for Future Research**

The limitations identified above suggest several directions for further research.

**First, broader data collection.** Future studies could expand the number of search queries, collect a wider range of relevant channels and videos, and compare YouTube discourse with other platforms where data access is lawful and methodologically reliable.

**Second, improved geographic identification.** Research could incorporate voluntarily disclosed or independently verified geographical information to distinguish between users residing inside Iran and Persian-speaking users elsewhere. Such information should be collected and analysed in accordance with privacy and ethical standards.

**Third, stronger multilingual model validation.** Larger human-annotated datasets could improve the reliability of sentiment classification, particularly for Persian and Arabic. Separate evaluation of sarcasm, political terminology, and context-dependent expressions would also be valuable.

**Fourth, integration of sentiment and political stance analysis.** Combining emotional classification with stance detection and qualitative analysis could provide a more comprehensive understanding of how users respond to military, diplomatic, and political developments.

**Fifth, more detailed event-based research.** Future studies could examine individual geopolitical developments separately, distinguish immediate from delayed reactions, and employ stronger temporal research designs.

**Sixth, comparative platform research.** Comparing YouTube with other social media platforms could help determine whether the observed patterns are specific to YouTube or appear across different digital environments.

**Finally, longitudinal research.** Extending the observation period beyond August 2026 would make it possible to examine whether the identified patterns persisted, weakened, or changed as the conflict environment evolved.

### **10.9. Overall Assessment of the Study's Limitations**

Despite these limitations, the study provides a structured empirical analysis of a substantial multilingual dataset collected through an official platform API.

Its main contribution lies in combining multilingual sentiment classification, temporal analysis, sensitivity checks, alternative aggregation approaches, and contextual examination of internet restrictions and geopolitical developments.

The limitations do not invalidate the descriptive findings. Rather, they define the boundaries within which those findings can be interpreted.

By distinguishing observed online sentiment from national public opinion, and descriptive associations from causal explanations, the study seeks to provide conclusions that are proportionate to the available evidence.

## **11. Conclusion**

### **11.1. Answering the Research Questions**

This study examined how sentiment was expressed in YouTube discussions associated with the Iran–United States conflict between 28 February and 21 August 2026, and how patterns differed across Persian-, English-, and Arabic-language comments.

The findings demonstrate that negative sentiment was the predominant category across the collected comments, accounting for 59.62% of the 13,904 comments included in the principal-period analysis.

However, this overall pattern concealed differences across language groups. English-language comments exhibited the highest proportion of negative sentiment (64.40%), followed by Persian-language comments (59.60%) and Arabic-language comments (50.89%). Arabic-language comments also contained a comparatively higher proportion of positive sentiment.

The temporal analysis further demonstrated that expressed sentiment was not constant throughout the observation period. Negative sentiment declined between March and May before increasing in June and reaching its highest substantial monthly level in July. These fluctuations indicate that the composition of online discourse changed over time, although the available evidence does not establish the causes of those changes.

The study also identified a higher proportion of negative sentiment among comments posted after the principal observation period. Nevertheless, differences in sample composition prevent this supplementary finding from being interpreted as a definitive continuation of the temporal trend.

Taken together, the results suggest that YouTube discussions associated with the conflict were characterised by substantial negative sentiment, but that its prevalence varied across language groups and over time.

### **11.2. Language, Temporal Context, and the Factors Associated with Variation**

Across the dimensions examined, language group and temporal context showed the clearest descriptive differences in sentiment patterns.

The negative sentiment share differed by 13.51 percentage points between English- and Arabic-language comments. The monthly negative sentiment share ranged from 48.90% in May to 64.13% in July, excluding February because of its very small sample.

By comparison, the difference between weeks containing selected geopolitical events and weeks without recorded events was approximately one percentage point. Alternative aggregation estimates were also relatively close, suggesting that the overall result was not entirely driven by a small number of highly active videos or channels.

The economic analysis identified an initial negative association between Brent crude oil prices and negative sentiment. However, the association weakened and was no longer statistically significant after low-volume weeks were excluded. The dollar index and VIX did not demonstrate statistically significant associations.

These results identify language composition and temporal variation as the most visible descriptive dimensions of variation in the collected data. They do not establish that either factor independently caused changes in sentiment. Differences in sample composition, video selection, channel characteristics, and model performance across languages may also have contributed to the observed patterns.

### **11.3. The Importance of Connectivity Context**

One of the central contributions of this research is its examination of multilingual online discourse alongside the connectivity conditions affecting access to digital platforms.

The analysis identified a substantial difference in the volume of Persian-language comments between the near-total shutdown period and the subsequent partial-restoration period. Persian-language comments represented approximately 10.0% of the classified sample during the former period, compared with approximately 37.2% during the latter.

This finding highlights an important methodological issue for digital research on countries experiencing internet restrictions: changes in the volume and composition of online discourse may reflect unequal access to communication platforms as well as changes in the willingness of users to express their views.

Most importantly, the geographical origin of Persian-language comments cannot be established through language identification alone. The findings therefore cannot be interpreted as a direct measurement of the attitudes of people residing inside Iran.

Recognising this distinction is essential to avoid overstating what social media data can reveal about national public opinion.

### **11.4. Methodological Contributions**

Beyond its substantive findings, the project demonstrates the value of an integrated and reproducible analytical workflow for multilingual social media research.

The study combined official YouTube API data collection, data preprocessing, multilingual sentiment classification, temporal aggregation, language-based comparison, confidence-based sensitivity analysis, alternative aggregation methods, and exploratory examination of geopolitical and economic contexts.

The use of multiple analytical approaches also helped assess the stability of the principal findings. In particular, the similarity between comment-, video-, and channel-level negative sentiment estimates suggests that the overall result was not exclusively driven by a small number of highly active videos or channels.

At the same time, differences in model agreement across languages demonstrate the importance of language-specific evaluation when applying automated natural language processing to politically sensitive multilingual data.

The project therefore illustrates both the analytical potential and the methodological challenges of using computational methods to study conflict-related online discourse.

### **11.5. Final Conclusion**

The central conclusion of this research is that expressed sentiment in the sampled YouTube discussions associated with the Iran–United States conflict was predominantly negative, but neither uniform across languages nor constant over time.

The differences between Persian-, English-, and Arabic-language comments demonstrate the importance of examining multilingual discourse separately rather than assuming that online reactions form a single homogeneous international public conversation.

The internet shutdown further illustrates that digital visibility is shaped not only by political attitudes but also by access to communication infrastructure. This is particularly important when studying Persian-language discussions and attempting to understand the relationship between online expression and conditions inside Iran.

Ultimately, computational analysis of social media can provide valuable evidence about the dynamics of conflict-related discourse, provided that its findings are interpreted within clearly defined methodological and contextual boundaries.

The study offers a reproducible foundation for future research combining multilingual natural language processing, digital political communication, and the study of international conflict.

## **References**

Board of Governors of the Federal Reserve System. (n.d.). *Nominal broad U.S. dollar index (DTWEXBGS).* Federal Reserve Bank of St. Louis, FRED. [https://fred.stlouisfed.org/series/DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS?utm_source=chatgpt.com)

Chicago Board Options Exchange. (n.d.). *CBOE volatility index: VIX (VIXCLS).* Federal Reserve Bank of St. Louis, FRED. [https://fred.stlouisfed.org/series/VIXCLS](https://fred.stlouisfed.org/series/VIXCLS?utm_source=chatgpt.com)

Google. (n.d.). *CommentThreads: list.* YouTube Data API. [https://developers.google.com/youtube/v3/docs/commentThreads/list](https://developers.google.com/youtube/v3/docs/commentThreads/list?utm_source=chatgpt.com)

Horizon-Labs. (n.d.). *Multilingual sentiment (base).* Hugging Face. [https://huggingface.co/Horizon-Labs/multilingual-sentiment-base](https://huggingface.co/Horizon-Labs/multilingual-sentiment-base?utm_source=chatgpt.com)

Independent International Fact-Finding Mission on the Islamic Republic of Iran. (2026). *Report of the Independent International Fact-Finding Mission on the Islamic Republic of Iran* (A/HRC/63/61). United Nations Human Rights Council. [https://digitallibrary.un.org/record/4132476](https://digitallibrary.un.org/record/4132476?utm_source=chatgpt.com)

Ohlsen, L. Y., & Zejnilovic, S. (2026, May 27). *Iran's Internet is partially restored, Cloudflare Radar data shows.* Cloudflare. [https://blog.cloudflare.com/iran-internet-partially-restored-may-2026/](https://blog.cloudflare.com/iran-internet-partially-restored-may-2026/?utm_source=chatgpt.com)

U.S. Energy Information Administration. (n.d.). *Crude oil prices: Brent – Europe (DCOILBRENTEU).* Federal Reserve Bank of St. Louis, FRED. [https://fred.stlouisfed.org/series/DCOILBRENTEU](https://fred.stlouisfed.org/series/DCOILBRENTEU?utm_source=chatgpt.com)
