# Tasks: Expand Data Engine & Global Filtering

- [x] refactor_mock_data: Implement `get_detailed_ads_data` with granular columns (Campaign, AdSet, Creative) in `modules/mock_data.py`. <!-- id: 0 -->
- [x] update_sales_mock: Add `New_Customers` and `Recurring_Customers` to `get_sales_data` in `modules/mock_data.py`. <!-- id: 1 -->
- [x] app_sidebar_filter: Implement `st.date_input` in `app.py` sidebar and implement date filtering logic immediately after data load. <!-- id: 2 -->
- [x] app_navigation_update: Update `option_menu` options to ["Visão Geral", "Marketing Ads", "Creative Lab", "Vendas"] in `app.py`. <!-- id: 3 -->
- [x] app_aggregation_fix: Apply `.groupby('Date')['Spend'].sum()` aggregation in "Visão Geral" tab to fix `charts.plot_revenue_vs_spend`. <!-- id: 4 -->
- [x] verify_dashboard_run: Run dashboard and verify all tabs load without errors and "Visão Geral" charts match the global filter. <!-- id: 5 -->
