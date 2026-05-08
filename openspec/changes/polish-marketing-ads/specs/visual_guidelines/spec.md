## ADDED Requirements

### Requirement: Pandas Styler Implementation
The view MUST use Pandas Styler to maintain numeric sorting while displaying formatted strings.

#### Scenario: Investment Column
- **Given** underlying data is Float (e.g., 5000.50) allowing sorting
- **When** the table is displayed
- **Then** the text MUST be formatted as String ("R$ 5.000,50") via `.style.format`
- **And** it MUST have a visual Horizontal Bar via `.style.bar` with Color Neon Cyan (#00F5FF)

#### Scenario: Impressions Column
- **Given** underlying data is Int (e.g., 15000) allowing sorting
- **When** the table is displayed
- **Then** the text MUST be formatted as String ("15.000") via `.style.format`
- **And** it MUST have a visual Horizontal Bar via `.style.bar` with Color Neon Purple (#9D50FF)
