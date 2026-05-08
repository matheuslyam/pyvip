# Implementation Plan - Neon Revival (Service Order #008)

## Goal Description
Restore the "High-Energy, Dark-Mode, Neon-Accent" aesthetic (Purple/Green) to the dashboard while maintaining multi-tenant data isolation.

## User Review Required
> [!IMPORTANT]
> This change will OVERRIDE any specific tenant "branding" colors in favor of the unified Neon Dark theme. Tenant logos and names will still be respected.

## Proposed Changes

### Configuration
#### [MODIFY] [.streamlit/config.toml](file:///d:/coding/projects/pyvip/.streamlit/config.toml)
- Set `primaryColor="#A855F7"`, `backgroundColor="#0B0E14"`, `secondaryBackgroundColor="#1A1E26"`, `textColor="#FFFFFF"`.

### UI Modules
#### [MODIFY] [style_utils.py](file:///d:/coding/projects/pyvip/modules/style_utils.py)
- Remove `inject_tenant_branding` dynamic logic.
- Implement hardcoded "Neon Glow" CSS (text-shadows, borders).

#### [MODIFY] [charts.py](file:///d:/coding/projects/pyvip/modules/charts.py)
- Revert `apply_neon_theme` to use `plotly_dark` and fixed Neon Palette.

#### [MODIFY] [app.py](file:///d:/coding/projects/pyvip/app.py)
- Update logo display to include CSS filter for better integration with dark theme.
- Ensure `config_manager` is used only for Content (Name, Logo), not Theme.

## Verification Plan

### Manual Verification
1.  **Run Application:** `streamlit run app.py` with `TENANT_ID=demo_client`.
2.  **Visual Check:**
    - Background should be Deep Black (`#0B0E14`).
    - Sidebar should be Steel Gray (`#1A1E26`).
    - Primary accent should be Electric Purple (`#A855F7`).
    - Charts should use Purple/Green/Blue palette.
    - Client logo should be visible but fit significantly into the dark theme.
