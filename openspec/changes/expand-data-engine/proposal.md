# Proposal: Expand Data Engine & Global Filtering

## 1. Goal
Upgrade the application to support granular data (Campaign/AdSet/Creative level), enabling advanced analysis features in future sprints. Simultaneously, implement a centralized Global Date Filter in the sidebar that persists across all views and immediately filters the data upon loading.

## 2. Context
The current data engine (`modules/mock_data.py`) aggregates data by day, which prevents detailed analysis of specific marketing assets. Additionally, date filtering logic acts locally or is missing, whereas a dashboard of this complexity requires a master global control.

## 3. Execution Strategy
We will refactor the `mock_data` module to generate detailed rows and update `app.py` to handle this new data structure. The "Visão Geral" tab will be patched to aggregate this granular data back to a daily view for its high-level charts, ensuring backward compatibility while paving the way for the new "Marketing Ads" and "Creative Lab" tabs.

## 4. Outcome
- **Data:** `df_ads` now contains multiple rows per date (Campaign/AdSet/Creative granularity).
- **UI:** Sidebar features a date range picker that instantly updates all four tabs.
- **Structure:** Navigation menu updated to ["Visão Geral", "Marketing Ads", "Creative Lab", "Vendas"].
