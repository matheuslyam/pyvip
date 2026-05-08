## 1. Implementation
- [x] update_utils: Ensure `modules/utils.py` has a `format_int_br(value)` function for thousands separators (e.g., '1.000') and that all formatters are callable.
- [x] refactor_marketing_chart: Update the `plot_campaign_performance` logic in `modules/charts.py` to use a dictionary map for renaming Axis Titles (Campanha, Investimento, ROAS).
- [x] refactor_marketing_table: Rewrite the table rendering in `app.py` (`render_marketing_ads_view`). Instead of using `st.column_config`, implement the `df.style` chain with `.format(...)` and `.bar(...)`.

## 2. Verification
- [x] Verify visually that "Investimento" column has a Cyan progress bar.
- [x] Verify visually that "Impressões" column has a Purple progress bar.
- [x] Verify visually that text in these columns is formatted (e.g., "R$ 5.000,00").
- [x] Click column headers and verify that sorting works correctly (Low to High/High to Low) based on numeric values.
- [x] Verify that Axis titles in the Marketing Ads chart are "Campanha" and "Investimento".
