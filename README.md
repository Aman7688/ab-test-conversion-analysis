# A/B Test Analysis: Landing Page Conversion

Statistical analysis of an A/B test comparing conversion rates between a control (old page) and treatment (new page) group, using a two-proportion z-test.

## Overview
- Cleaned 294,478 raw records down to 290,584 valid records by removing group/page mismatches and duplicate users
- Calculated conversion rates and ran a two-proportion z-test to determine statistical significance
- Visualized results with a conversion rate comparison chart

## Key Findings
- Control conversion rate: 12.04% | Treatment conversion rate: 11.88%
- Z-statistic: 1.31, P-value: 0.19
- **Result: No statistically significant difference (p > 0.05)** — the new page does not improve conversion rate; recommend NOT rolling it out, or investigate further before deployment

## Tools Used
Python (Pandas, SciPy, Statsmodels, Matplotlib)

## Files
- `clean_and_test.py` — data cleaning, hypothesis testing, visualization
- `explore.py` — initial data exploration and quality checks
- `ab_data_cleaned.csv` — cleaned dataset used for analysis
- `conversion_rate_comparison.png` — result visualization

## Dataset
[A/B Testing Dataset](https://www.kaggle.com/datasets/zhangluyuan/ab-testing) (Kaggle)