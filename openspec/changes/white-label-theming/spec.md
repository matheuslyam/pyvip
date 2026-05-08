# Spec: White Label Theme Engine & Dynamic Branding

## 1. Configuration Layer (`config/tenants.yaml`)
Create centralized YAML to store branding metadata.

### Structure
```yaml
default:
  display_name: "Default Tenant"
  primary_color: "#..."
  secondary_color: "#..."
  background_color: "#..."
  logo_url: "..."
  font_family: "Inter, sans-serif"

demo_client:
  display_name: "Demo Client"
  primary_color: "#4A90D9"
  secondary_color: "#1E2A38"
  background_color: "#0E1117"
  neutral_color: "#FAFAFA"
  logo_url: "assets/logo.png"
  font_family: "Inter, sans-serif"
```

## 2. Theme Manager (`modules/config_manager.py`)
Singleton class `ConfigManager`.
- **Logic:**
  - Read `os.getenv("TENANT_ID", "default")`.
  - Load `config/tenants.yaml`.
  - Return branding config via `get_theme()`.
  
## 3. Dynamic UI Injection (`modules/style_utils.py`)
Utility to inject CSS via `st.markdown(unsafe_allow_html=True)`.
- **Target:**
  - Override `.stApp`.
  - Override `[data-testid="stSidebar"]`.
  - Override primary buttons (`div.stButton > button`).
  - Override metric colors.

## 4. Dashboard Refactoring (`app.py`)
- Remove hardcoded brand names/colors.
- Use `ConfigManager` to set page config (title, icon).
- Display dynamic logo/name in sidebar.
- Update charts in `modules/charts.py` to use `theme.primary_color`.

## 5. Verification (`check_tenant.py`)
Script to verify loaded config.
```python
from modules.config_manager import ConfigManager
cm = ConfigManager()
print(f"Active Tenant: {cm.tenant_id}")
print(f"Config: {cm.config}")
```
