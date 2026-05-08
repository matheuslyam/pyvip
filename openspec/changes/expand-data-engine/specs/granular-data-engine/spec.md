# Spec: Granular Data Engine

## ADDED Requirements

### Requirement: Granular Ads Data
The system MUST generate ad performance data at the granular level (Campaign/AdSet/Creative) rather than pre-aggregated daily totals.

#### Scenario: Data Generation
- **Given** `get_detailed_ads_data` is called with `days=30`
- **When** the DataFrame is returned
- **Then** it MUST contain columns: `Date`, `Campaign_Name`, `AdSet_Name`, `Ad_Name`, `Creative_Image`, `Spend`, `Impressions`, `Clicks`, `CPC`, `CTR`, `LP_Views`, `Add_to_Cart`, `Initiate_Checkout`, `Purchases`, `Revenue`, `ROAS`
- **And** there must be multiple rows for the same `Date` (representing different creatives).

### Requirement: Enhanced Sales Data
The sales data generator MUST track customer types to support future cohort analysis.

#### Scenario: Customer Segmentation
- **Given** `get_sales_data` is called
- **When** the DataFrame is returned
- **Then** it MUST include `New_Customers` and `Recurring_Customers` columns.
