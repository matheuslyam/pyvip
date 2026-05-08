# Spec: Visual Rollback & Neon Revival

## 1. Theme Configuration (`.streamlit/config.toml`)
Force the following theme values:
```toml
[theme]
primaryColor = "#A855F7"
backgroundColor = "#0B0E14"
secondaryBackgroundColor = "#1A1E26"
textColor = "#FFFFFF"
font = "sans serif"
```

## 2. Global CSS Injection (`modules/style_utils.py`)
- **Metrics:** `st.metric` values should have a subtle glow (text-shadow).
- **Sidebar:** Darker than main body (`#0A0A0B`) with neon border-right (`1px solid #A855F7`).
- **Tables/Grids:** Enforce dark theme (`background-color: #141416`, `color: #E2E8F0`).
- **Remove:** Dynamic color injection logic based on `config_manager` (keep only content logic).

## 3. Logo Adaptation (`app.py`)
- Apply CSS filter to tenant logos: `filter: brightness(1.2) contrast(1.1);`.
- Ensure logo container fits within the neon aesthetic.

## 4. Plotly Charts (`modules/charts.py`)
- **Template:** `plotly_dark`.
- **Palette:** `["#A855F7", "#22C55E", "#3B82F6"]` (Purple, Green, Blue).
- **Background:** Transparent (`rgba(0,0,0,0)`).
- **Font:** Inter, White (`#FFFFFF`).

## 5. Verification
- **Visual Check:** Verify dashboard has returned to dark/neon look.
- **Tenant Content:** Verify that `TENANT_ID=demo_client` still shows correct logo/name, but with the neon theme.
