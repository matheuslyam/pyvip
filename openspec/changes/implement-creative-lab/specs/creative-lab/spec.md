# Spec: Creative Lab View

## ADDED Requirements

### Requirement: Creative Format Parsing
The system MUST categorize creatives based on their naming convention.

#### Scenario: Categorization Logic
- **Given** a creative name
- **When** the parsing logic runs
- **Then** if it starts with "Img", Format is "Image".
- **And** if it starts with "Vid", Format is "Video".
- **And** otherwise, Format is "Unknown".

### Requirement: Format Battle Visual
The view MUST compare performance between formats.

#### Scenario: Donut Chart
- **Given** ad data grouped by Format
- **When** the Format Battle chart renders
- **Then** it MUST be a Donut chart showing `ROAS` by `Format`.

### Requirement: Creative Matrix Visual
The view MUST visualize the relationship between click-through rate and return on ad spend.

#### Scenario: Scatter Plot
- **Given** ad data grouped by Creative
- **When** the Creative Matrix renders
- **Then** the X-axis MUST be `CTR`.
- **And** the Y-axis MUST be `ROAS`.
- **And** the bubble size MUST be `Spend`.

### Requirement: Best & Worst List
The view MUST display actionable lists of top and bottom creatives.

#### Scenario: Top 3 Display
- **Given** aggregated creative data
- **When** rendering the lists
- **Then** show Top 3 by ROAS ("Best") and Bottom 3 by ROAS (filtering for significant spend) ("Worst").
