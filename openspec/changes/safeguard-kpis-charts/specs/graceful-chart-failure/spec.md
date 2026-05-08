# graceful-chart-failure

## ADDED Requirements

### Requirement: Empty DataFrame Guard
All charting functions MUST check if the input DataFrame is empty before attempting to plot.

#### Scenario: Rendering Chart with No Data
- Given I am viewing a dashboard with a date filter that yields no results
- When the chart function receives an empty DataFrame
- Then it returns a placeholder figure (e.g., with text "Sem dados suficientes")
- And the application does not crash or show a library error
