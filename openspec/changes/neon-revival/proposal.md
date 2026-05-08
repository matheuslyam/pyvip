# Proposal: Visual Rollback & Neon Revival (Service Order #008)

## Context
Service Order #008 calls for a complete "Visual Rollback" to restore the application's High-Energy, Dark-Mode, Neon-Accent aesthetic (Purple/Green). The recent corporate "Champagne/Navy" theme is sterile and must be replaced, while retaining the multi-tenant data functionality.

## Goal
Restore the "Cyberpunk/Fintech" visual identity across the entire application, overriding any corporate styling while keeping tenant differentiation for logos and names only.

## Why
- **Vibe Restoration:** The current aesthetic lacks the desired energy.
- **Brand Consistency:** The core product identity is Neon/Dark; white-labeling should adapt content, not degrade the visual experience.

## Scope
1.  **Theme Reset:** Hardcode Neon/Dark theme in `.streamlit/config.toml`.
2.  **Global CSS:** Inject neon glow effects and enforce dark backgrounds via `style_utils.py`.
3.  **Logo Adaptation:** Apply filters to tenant logos to ensure they fit the dark aesthetic.
4.  **Charts:** Revert to `plotly_dark` and Neon palette in `charts.py`.
5.  **Clean Up:** Remove corporate color logic from `config_manager` usage in UI (keep data/content logic).
