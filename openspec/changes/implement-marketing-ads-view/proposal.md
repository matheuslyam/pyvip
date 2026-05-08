# Proposal: Implement Marketing Ads View

## 1. Goal
Implement the "Marketing Ads" view in the dashboard to enable detailed analysis of Campaign and AdSet performance, specifically helping users debug low ROAS.

## 2. Context
The "Visão Geral" is complete. The "Marketing Ads" tab currently shows a placeholder. We need to implement the actual logic to display KPIs, a Campaign Performance bar chart, and a detailed granular table with visual indicators.

## 3. Execution Strategy
We will implement a `render_marketing_ads_view` function (likely in `app.py` or a new module) that:
1. Calculates specific KPIs (CTR, CPC, CPM, Clicks) from the filtered `df_ads`.
2. Uses Plotly Express for the Campaign Performance bar chart.
3. Uses `st.dataframe` with `column_config` for the granular table.
4. Integrates this view into the existing navigation logic in `app.py`.

## 4. Outcome
- **UI:** A fully functional "Marketing Ads" tab.
- **Visuals:** Bar chart of Spend by Campaign (colored by ROAS) and a detailed table.
- **Metrics:** Top-row KPIs for quick performance assessment.
