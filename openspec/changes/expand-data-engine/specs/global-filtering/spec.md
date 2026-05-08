# Spec: Global Filtering & Navigation

## ADDED Requirements

### Requirement: Global Date Filter
A centralized date control in the sidebar MUST filter all data loaded into the application.

#### Scenario: Filtering Data
- **Given** the user selects a date range in the sidebar `st.date_input`
- **When** the data is loaded via `load_data`
- **Then** the global DataFrames (`df_sales`, `df_ads`) MUST be strictly filtered to that range *before* being passed to any tab or chart.

### Requirement: Granular Data Aggregation
The "Visão Geral" tab MUST aggregate granular data to maintain correct visualization of daily trends.

#### Scenario: Revenue vs Spend Chart
- **Given** `df_ads` contains multiple rows per date
- **When** plotting the Revenue vs Spend chart in "Visão Geral"
- **Then** `Spend` MUST be summed by `Date` so the line chart shows total daily spend, not individual ad spend.

### Requirement: Navigation Architecture
The application navigation MUST reflect the new module structure.

#### Scenario: Menu Options
- **Given** the application runs
- **When** the sidebar menu renders
- **Then** the options MUST be exactly: `["Visão Geral", "Marketing Ads", "Creative Lab", "Vendas"]`.
