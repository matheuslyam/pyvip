# Spec: Design Foundation - Theme

## ADDED Requirements

### Requirement: Obsidian Theme Configuration
The app MUST use the defined color palette natively.

#### Scenario: Config File
File: `.streamlit/config.toml`

Content:
```toml
[theme]
primaryColor = "#D9FF41"          # Neon Lime
backgroundColor = "#0A0A0B"       # Obsidian Black
secondaryBackgroundColor = "#141416" # Card Surface
textColor = "#F4F4F5"             # Off-white
font = "sans serif"
```

### Requirement: Custom CSS Styling
The app MUST override default Streamlit styles to achieve the "Card" look.

#### Scenario: CSS Injection
Action: Inject via `st.markdown(..., unsafe_allow_html=True)`.

- **Font**: Import 'Inter' from Google Fonts.
- **Cards**: `div[data-testid="metric-container"]` MUST have:
  - Background: `#141416`
  - Border: `1px solid #232326`
  - Radius: `16px`
- **Sidebar**: `section[data-testid="stSidebar"]` MUST have Background `#0A0A0B` and Border-Right `1px solid #232326`.
