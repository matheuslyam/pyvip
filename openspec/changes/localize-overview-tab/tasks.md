## 1. Implementation
- [x] update_utils: Add `format_date_br(date_obj)` to `modules/utils.py`.
- [x] refactor_overview_table: In `app.py`, apply formatters to the "Últimas Transações" dataframe and rename all columns to PT-BR headers.
- [x] refactor_bubble_chart: In `modules/charts.py` (`plot_campaign_scatter` or similar), update labels dict to translate 'Clicks'->'Cliques' and 'Impressions'->'Impressões'.

## 2. Verification
- [x] Verify visually that dates in "Últimas Transações" are `dd/mm/yyyy HH:MM`.
- [x] Verify visually that currency values are `R$ X.XXX,XX`.
- [x] Verify visually that table headers are in Portuguese (Data/Hora, Receita, etc.).
- [x] Check Bubble Chart axes labels are "Cliques" and "Impressões".
