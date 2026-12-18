# MLM Project 1 — Section K (005_026_032)

**Machine Learning for Managers (2026)**

**Topic:** Consumer sentiment and purchasing readiness across automobiles, housing and consumer durables (Michigan Consumer Surveys Microdata, 1978–2025).

| Group member | Roll no. | Method | Industry focus | Python prefix |
|---|---:|---|---|---|
| Aks Patidar | 75005 | K-Means and PCA | Automobile | `ap005_` |
| Harshita Gangwani | 75026 | DBSCAN and PCA | Real estate | `hg026_` |
| Michellepreet Kaur | 75032 | Spectral Clustering and PCA | Consumer durables | `mk032_` |

**Data source:** [James Bailey, Michigan Consumer Surveys Microdata 1978–2025 (Kaggle)](https://www.kaggle.com/datasets/jamesbailey0/michigan-consumer-surveys-microdata-1978-2025). Original data attributed to the Surveys of Consumers, Survey Research Center, University of Michigan.

## Reproducibility

The Colab notebook can download the dataset directly from its original Kaggle page using `kagglehub`. No Google Drive connection is required. Once a distributable ZIP has been added at `data/Michigan Data.zip`, the notebook can automatically use that GitHub copy instead.

**Dataset hosting status:** The original ZIP is **not yet uploaded to this repository**. The dataset's redistribution permissions need confirmation before republishing the raw microdata. The original Kaggle page remains the live source.

## Project method

- Deterministic 5,001-record individual samples; seeds 5, 26 and 32.
- Group comparison on the merged sample.
- Data validation, missing responses, descriptive statistics, clustering and PCA.
- Clustering model quality and group analysis, with historical and survey-weighted business profiles.
- Report and real AI-assistance prompt logs supplied in the final notebook.

**Note:** Results and individual contributions must be validated by the group before submission. Consumer buying attitudes are not actual purchase records.
