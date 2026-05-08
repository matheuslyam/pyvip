# Change: Sprint 4.4 - Sales View Polish

## Why
The "Sales" tab shows mixed English/Portuguese terms in the Funnel chart and technical labels in the Heatmap chart. Standardizing these to PT-BR applies the final polish to the dashboard's localization.

## What Changes
- **Refactor Funnel Chart**: Update `plot_sales_funnel` in `modules/charts.py` to translate stage names before plotting.
- **Refactor Heatmap**: Update `plot_sales_heatmap` in `modules/charts.py` to localize axis titles and color bar labels.

## Impact
- **Affected specs**: `localization`
- **Affected code**: `modules/charts.py`
