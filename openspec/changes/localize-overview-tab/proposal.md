# Change: Sprint 4.1 - Overview Polish & Localization

## Why
The dashboard currently displays raw database formats (e.g., YYYY-MM-DD, 4956.255, New_Customers). This breaks the immersion for a Brazilian client. We need to format these values strictly for display to ensure the "Client-Ready" premium aesthetic.

## What Changes
- **Utils Update**: Add `format_date_br` function to `modules/utils.py`.
- **Table Refactoring**: In `render_overview_view`, apply formatting to the DataFrame columns before display:
    - Convert Date to `dd/mm/yyyy HH:MM`.
    - Convert Revenue to string `R$ X.XXX,XX`.
    - Convert Conversion_Rate to string `X,XX%`.
    - Rename columns (`New_Customers` -> `Novos Clientes`, etc.).
- **Chart Labels**: Update the Bubble Chart (Dispersão) in `modules/charts.py` to use Portuguese labels for Axes (Cliques, Impressões).

## Impact
- **Affected specs**: `localization`
- **Affected code**: 
    - `modules/utils.py`
    - `app.py` (Overview View)
    - `modules/charts.py`
