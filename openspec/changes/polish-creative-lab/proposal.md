# Change: Sprint 4.3 - Creative Lab Polish

## Why
The "Creative Lab" tab is functional but displays raw database values (e.g., `Vid_Depoimento`) and English terms ("Spend", "Image"). We need to clean this up for a "Client-Ready" presentation, ensuring 100% localization and professional formatting.

## What Changes
- **Data Cleaning**: Add `clean_creative_name` to `modules/utils.py` to strip technical prefixes (`Img_`, `Vid_`) and replace underscores.
- **Chart Labels**: Refactor `modules/charts.py` to localize axis titles and legends in `plot_format_battle` and `plot_creative_matrix`.
- **UI Refactoring**: Update `app.py` to use the cleaner function and translate "Spend" to "Invest." in the Unicorns/Zombies cards.

## Impact
- **Affected specs**: `localization`
- **Affected code**:
    - `modules/utils.py`
    - `modules/charts.py`
    - `app.py`