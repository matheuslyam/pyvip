# Proposal: Sprint 3.3 - Chart Refactoring (Visual Harmony)

## 1. Goal
Harmonize all Plotly visualizations with the "Bruna Analytics" design system (Obsidian/Neon), ensuring transparency, correct typography, and brand colors.

## 2. Context
The UI shell is dark and styled, but the charts inside rely on default Plotly themes or inconsistent custom settings. We need a unified "Theme Engine" to ensure all charts look like they belong to the same premium interface.

## 3. Execution Strategy
- **Theme Helper**: Update `modules/charts.py` to include a robust `apply_neon_theme(fig)` that handles transparency, fonts, and grid lines globally.
- **Color Palette**: Define `NEON_COLORS = ['#D9FF41', '#00F5FF', '#9D50FF', '#FF006E']`.
- **Refactoring**: Update every chart function to:
  - Use the custom color sequence/map.
  - Handle localized keys (e.g., "Imagem" instead of "Image").
  - Call `apply_neon_theme(fig)` at the return.

## 4. Outcome
- **Seamless Integration**: Charts have 100% transparent backgrounds.
- **Brand Consistency**: Data points use Neon Green, Cyan, or Purple.
- **Readability**: Axis text matches the UI font (Inter).
