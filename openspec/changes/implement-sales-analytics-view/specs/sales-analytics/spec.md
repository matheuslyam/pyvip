# Spec: Sales View

## ADDED Requirements

### Requirement: Conversion Funnel
The view MUST visualize the drop-off between user journey stages.

#### Scenario: Funnel Rendering
- **Given** mock funnel data (Sessions -> Add to Cart -> Checkout -> Purchase)
- **When** the Funnel chart renders
- **Then** it MUST use a `go.Funnel` chart.
- **And** it MUST show the conversion rate between each stage (percent retained).
- **Style:** Use a neon color scale to match the dashboard theme.

### Requirement: Payment Mix Analysis
The view MUST show the distribution of payment methods.

#### Scenario: Payment Chart
- **Given** mock payment data (Credit Card, Pix, Boleto)
- **When** the Payment Mix renders
- **Then** it MUST be a Donut chart showing % of Orders by Method.

### Requirement: Sales Heatmap (Prime Time)
The view MUST identify the best times for sales to inform ad scheduling.

#### Scenario: Heatmap Rendering
- **Given** hourly sales data (Day of Week vs. Hour of Day)
- **When** the Heatmap renders
- **Then** X-Axis MUST be Hour (0-23).
- **And** Y-Axis MUST be Day of Week (Mon-Sun).
- **And** Color Intensity MUST represent `Sales_Volume`.
- **Style:** Use a "Hot" color scale (Black/Red/Yellow) or the dashboard's "Viridis/Plasma" theme/Neon palette.
