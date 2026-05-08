Markdown

# PROJECT: PyVip System (Nexus Dashboard)

## 1. IDENTITY & VISION
**The PyVip System** is a high-performance, visually immersive Business Intelligence dashboard tailored for Marketing & Sales analytics.
* **Target Audience:** High-ticket clients (e.g., "Bruna") who need to visualize Sales and Facebook Ads performance.
* **Primary Goal:** To be "Client-Ready" immediately. The aesthetic must be premium, authoritative, and futuristic to sell the value of data automation.
* **Philosophy:** "Vibe Coding". We prioritize development speed and high-impact visuals. If it works but looks ugly, it is a bug.

## 2. THE IRON LAWS (Immutable Principles)
1.  **Python Supremacy:** We do not write separate HTML, CSS, or JS files. All styling is injected via Python wrappers (Streamlit `st.markdown`). We do not use PHP or Node.js.
2.  **No "Default" Looks:** Standard Streamlit widgets and white Plotly backgrounds are strictly forbidden. Everything must follow the **Neon Obsidian** design system.
3.  **Visuals First:** A feature is only complete when it looks stunning in Dark Mode.
4.  **Containerized:** The project lives in Docker. If it doesn't run via `docker-compose`, it doesn't exist.

## 3. TECH STACK (Strict)
* **Core Engine:** Python 3.10+
* **Framework:** `streamlit` (Rendering)
* **Visualization:** `plotly.graph_objects` & `plotly.express` (Interactive Charts)
* **Data Processing:** `pandas` (ETL & Manipulation)
* **Styling:** Custom CSS injected via `modules/style.py` + `streamlit-option-menu`.
* **Infrastructure:** Docker & Docker Compose.

## 4. DESIGN SYSTEM: "NEON OBSIDIAN"
The UI must strictly adhere to this palette and behavior to maintain the Cyberpunk/Tech vibe.

### Color Palette
* **Background (Canvas):** `#050505` (Deep Obsidian)
* **Card Background:** `#0A0A0A`
* **Primary Accent (Success/Info):** `#00F3FF` (Cyan Neon)
* **Secondary Accent (Navigation):** `#7000FF` (Electric Purple)
* **Alert/Highlight (Cost/Action):** `#FF0055` (Neon Pink)
* **Text Main:** `#E5E5E5`
* **Text Muted:** `#6B7280`

### Visual Components
* **Cards:** Must use the `.nexus-card` CSS class (HTML injected via Python).
* **Charts:** Must use the `apply_neon_theme()` wrapper to remove backgrounds and apply neon gridlines.
* **Tables:** Headers must be dark with neon borders; cells must be transparent/dark.

## 5. ARCHITECTURE & FOLDER STRUCTURE
The Agent must respect this modular separation of concerns:

```text
/pyvip
├── .streamlit/        # Visual config (Theme & Layout settings)
├── assets/            # Static images
├── data/              # Raw data sources (CSV/JSON)
├── modules/           # APPLICATION LOGIC
│   ├── style.py       # CSS Injection & Design System definitions
│   ├── charts.py      # Plotly functions (Visuals)
│   ├── data_loader.py # Pandas processing (ETL)
│   └── mock_data.py   # Data generation for dev/testing
├── app.py             # Main Entry Point (Layout assembly)
├── Dockerfile         # Environment definition
└── docker-compose.yml # Orchestration
6. DATA CONVENTIONS
Dates: Always convert dates to String (YYYY-MM-DD) before performing merges between DataFrames to avoid timestamp mismatches.

Currency: Display as R$ X,XXX.XX (Brazilian Real format).

Percentage: Display with 1 or 2 decimal places (e.g., 12.5%).

End of Context.