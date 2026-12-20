# India Fitness Consumer Insights & Market Intelligence Study

An end-to-end market research and consumer analytics project exploring India's fitness industry through exploratory data analysis, conjoint choice modelling, market sizing and scenario-based forecasting.

## Project Overview

This project examines the Indian fitness market, focusing on gym memberships, fitness applications and home workouts among the 18–40 age segment.

The study combines secondary industry research with synthetic consumer and conjoint datasets to demonstrate an end-to-end consumer insights workflow.

**Important:** Consumer survey and conjoint datasets are synthetic and were generated for analytical demonstration. They do not represent actual survey respondents or validated consumer preferences.

## Research Objectives

- Understand India's commercial fitness market and projected growth.
- Analyse consumer demographics, fitness motivations and participation barriers.
- Examine subscription behaviour, spending preferences and discontinuation patterns.
- Evaluate price, service format, coaching and access flexibility through conjoint analysis.
- Develop market sizing scenarios and strategic business recommendations.

## Analytical Workflow

| Notebook | Analysis |
|---|---|
| 01 | Data Cleaning & Quality Assessment |
| 02 | Consumer Research & Exploratory Data Analysis |
| 03 | Conjoint Analysis & Choice Modelling |
| 04 | Market Sizing & Forecasting |

## Key Findings

### Market Overview

- 2024 commercial fitness market revenue: ₹16,200 crore.
- Published 2030 projection: ₹37,700 crore.
- 2024 commercial fitness membership base: 12.3 million.

### Synthetic Consumer Analysis

- General health was the leading generated fitness motivation (30.8%).
- Lack of time was the leading generated participation barrier (25.4% of valid responses).
- 57.1% of the synthetic sample was classified as currently paying for fitness subscriptions.
- Lack of usage was the leading recorded discontinuation reason (28.3% of records with a specified reason).

### Conjoint Analysis

Relative attribute importance in the simulated choice design:

| Attribute | Relative Importance |
|---|---:|
| Monthly Price | 55.82% |
| Access Flexibility | 17.09% |
| Service Format | 14.92% |
| Coaching Type | 12.16% |

These estimates describe the synthetic experimental design, not actual Indian consumer preferences.

## Technology Stack

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Statsmodels
- Google Colab
- Google Sheets
- Looker Studio

## Dashboard

The Looker Studio dashboard contains four sections:

1. India Fitness Market Overview
2. India Fitness Consumer Insights
3. India Fitness Subscription & Pricing Insights
4. India Fitness Conjoint & Choice Modelling

Dashboard link: [https://datastudio.google.com/reporting/d6bca19e-7c86-4d70-8e60-4d0fc85fbcaa]

## Research Report

The complete executive research report is available in the `reports/` directory.

## Project Structure

```text
india-fitness-consumer-insights/
│
├── README.md
├── data/
│   ├── synthetic/
│   └── secondary_market/
├── notebooks/
│   ├── 01_Data_Cleaning.ipynb
│   ├── 02_Consumer_EDA.ipynb
│   ├── 03_Conjoint_Analysis.ipynb
│   └── 04_Market_Sizing_Forecasting.ipynb
├── dashboard/
│   └── dashboard_screenshots/
├── reports/
│   └── Executive_Research_Report.pdf
└── documentation/
    ├── methodology.md
    ├── data_dictionary.csv
    └── research_questionnaire.md
```

## Limitations

- Consumer and conjoint datasets are synthetic.
- Market benchmarks cover commercial fitness facilities and related personal training, not the entire digital fitness economy.
- Market sizing scenarios are illustrative assumptions.
- Findings should be validated through real primary research before commercial application.

## Author

Independent portfolio research project demonstrating consumer analytics, market intelligence, statistical modelling and business-oriented insight communication.
