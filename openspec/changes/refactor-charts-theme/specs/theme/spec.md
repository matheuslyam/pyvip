# Spec: Chart Design System - Theme

## ADDED Requirements

### Requirement: Global Chart Theme
All charts MUST share a common dark/neon aesthetic.

#### Scenario: Theme Application
Function: `apply_neon_theme(fig)`
Logic:
- `paper_bgcolor = 'rgba(0,0,0,0)'` (Transparent)
- `plot_bgcolor = 'rgba(0,0,0,0)'` (Transparent)
- `font_color = '#F4F4F5'`
- `font_family = 'Inter, sans-serif'`
- Grid: `gridcolor = '#333333'`, `zeroline = False` for both axes.
- Hover: Dark background `#1A1C24` with `#333` border.

### Requirement: Brand Palette Enforcement
Charts MUST use the client's colors.

#### Scenario: Color Sequence
Palette List: `['#D9FF41', '#00F5FF', '#9D50FF', '#FF006E']`
- 1st Series: Neon Green
- 2nd Series: Cyan
- 3rd Series: Purple
- Alert: Pink/Magenta
