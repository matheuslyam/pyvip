# Proposal: Implement Sales Analytics View

## 1. Goal
Implement the "Vendas" (Sales) view to provide deep insights into conversion efficiency, payment preferences, and sales timing (heatmap), completing the MVP.

## 2. Context
We have the traffic source (Ads) and the creative analysis (Creative Lab). Now we need the "Bottom of Funnel" view. The user needs to see the conversion funnel to identify drop-offs, understand payment methods to optimize checkout, and visualize peak sales hours.

## 3. Execution Strategy
1.  **Data Update:** Extend `modules/mock_data.py` with two new functions:
    -   `get_funnel_data()`: Returns stages (Sessions, Add to Cart, Checkout, Purchase).
    -   `get_hourly_sales_data()`: Returns a DataFrame with DayOfWeek, Hour, and Sales_Volume for the heatmap.
2.  **Visuals:** Add `plot_sales_funnel`, `plot_payment_mix`, and `plot_sales_heatmap` to `modules/charts.py`.
3.  **View Implementation:** Create `render_sales_view` in `app.py`.
4.  **Layout:** Top KPIs (AOV, Conversion), Funnel + Payment Mix (Middle), Heatmap (Bottom).

## 4. Outcome
-   **Visuals:** Interactive Funnel, Pie Chart for Payments, Density Heatmap for time analysis.
-   **Business Value:** Identifies checkout friction and prime time for ad scaling.
