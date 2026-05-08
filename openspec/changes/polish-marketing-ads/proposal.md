# Change: Sprint 4.2 - Marketing Ads Polish (The Styler Approach)

## Why
We have a trade-off dilemma: converting numbers to Strings allows correct formatting (e.g., "R$ 1.000,00") but breaks sorting and native Streamlit progress bars. Keeping raw numbers allows bars/sorting but looks "ugly" (US format).
The goal is to achieve a "Premium" look for the Marketing Ads data table by combining Brazilian Formatting with Visual Progress Bars, without losing the ability to sort numeric data.

## What Changes
- **Utils Update**: Verify and ensure `modules/utils.py` functions can be passed as callables to Pandas Styler.
- **Chart Labels**: Refactor `modules/charts.py` to use a dictionary map for renaming Axis Titles (Campanha, Investimento, ROAS).
- **Table Rendering Logic**: Rewrite the table rendering in `app.py`. Instead of using `st.column_config`, implement the `df.style` chain:
    - `.format(...)` for texts.
    - `.bar(...)` for the visual metrics (Investimento, Impressões) using the project's Neon Palette.
    - Ensure underlying data remains numeric for sorting.

## Impact
- **Affected specs**: `visual_guidelines`
- **Affected code**:
    - `modules/utils.py`
    - `modules/charts.py`
    - `app.py`
