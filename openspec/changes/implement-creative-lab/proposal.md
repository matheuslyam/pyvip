# Proposal: Implement Creative Lab View

## 1. Goal
Implement the "Creative Lab" view to enable detailed analysis of ad creatives, specifically categorizing them by format (Image vs. Video) and identifying high-performing "Unicorns" vs. underperforming "Zombies".

## 2. Context
The "Marketing Ads" view helps with Campaign/AdSet analysis. Now we need to drill down into the creative assets themselves. The user requires specific naming conventions for parsing formats and visuals to compare them.

## 3. Execution Strategy
1.  **Data Alignment:** Update `modules/mock_data.py` to generate `Creative_Name`s with strict prefixes ("Img_", "Vid_") to support the requested parsing logic.
2.  **Visuals:** Add `plot_format_battle` (Donut) and `plot_creative_matrix` (Scatter) to `modules/charts.py`.
3.  **View Implementation:** Implement `render_creative_lab_view` in `app.py` with the "Unicorn/Zombie" list logic.
4.  **Integration:** Connect to the sidebar menu.

## 4. Outcome
-   **Data:** `Creative_Name` aligns with "Img/Vid" convention.
-   **UI:** "Creative Lab" tab operational.
-   **Visuals:** Format comparison and Matrix scatter plot.
-   **Insights:** Automated list of best/worst creatives.
