# Proposal: Sprint 4.6 - "Safety Net" (Zero Division & Empty States)

## Goal
Prevent the dashboard from crashing when analyzing empty datasets or zero values (common in early-stage campaigns).

## Context
Currently, KPI calculations perform direct division (e.g., Revenue / Spend). If Spend is 0, the app raises a ZeroDivisionError. Also, plotting charts with empty DataFrames causes internal library errors.

## Execution Strategy
**Utils Update**: Add a `safe_div(numerator, denominator)` function to `modules/utils.py`.  
Logic: `if denominator == 0: return 0 else: return numerator / denominator`.

**KPI Refactor**: In `app.py`, replace all manual divisions for ROAS, CTR, and AOV with `utils.safe_div`.

**Chart Protection**: In `modules/charts.py`, add a guard clause at the start of every plot function:  
`if df.empty: return go.Figure().add_annotation(text="Sem dados suficientes")`

## Outcome
- ROAS displays "0.00x" instead of crashing.
- Empty charts show a clean "Sem dados" message instead of a red error box.
