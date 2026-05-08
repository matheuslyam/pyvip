# Spec: Marketing Ads View

## ADDED Requirements

### Requirement: Marketing Ads KPIs
The view MUST display high-level performance metrics for the selected period.

#### Scenario: Displaying KPIs
- **Given** the user selects "Marketing Ads"
- **When** the page renders
- **Then** it MUST display the following KPIs at the top:
    - Average CTR (Click-Through Rate)
    - Average CPC (Cost Per Click)
    - CPM (Cost Per Mille)
    - Total Clicks

### Requirement: Campaign Performance Visualization
The view MUST visualize campaign spend efficiency.

#### Scenario: Bar Chart Rendering
- **Given** filtered ad data
- **When** the Campaign Performance chart renders
- **Then** it MUST be a horizontal bar chart showing `Spend` by `Campaign_Name`.
- **And** the bars MUST be colored by `ROAS` to highlight efficiency.

### Requirement: Granular Performance Table
The view MUST provide a detailed tabular breakdown of ad performance.

#### Scenario: Table Rendering
- **Given** filtered ad data
- **When** the granular table renders
- **Then** it MUST be grouped/granulated by `Campaign_Name` and `AdSet_Name`.
- **And** it MUST use `column_config` to display visual progress bars for `Spend` and `Impressions` columns inside the table.
