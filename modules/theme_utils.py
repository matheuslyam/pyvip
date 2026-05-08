import streamlit as st

def inject_neon_theme():
    """
    Injeta CSS hardcoded para o tema Neon Revival (Service Order #008).
    Ignora configurações dinâmicas de cores de tenant para o TEMA.
    Define variáveis CSS para compatibilidade com componentes existentes.
    """
    primary = "#A855F7" # Electric Purple
    background = "#0B0E14" # Deep Space Black
    secondary_bg = "#1A1E26" # Steel Gray
    text = "#FFFFFF"
    alert = "#FF006E" # Pink for Alerts
    success = "#22C55E" # Neon Green
    
    css = f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap');

        :root {{
            --brand-primary: {primary};
            --brand-secondary: {secondary_bg};
            --brand-alert: {alert};
            --brand-success: {success};
            --bg-card: #141416;
        }}

        /* Font & Body */
        html, body, [class*="css"] {{
            font-family: 'Inter', sans-serif;
            color: {text};
        }}

        /* App Background */
        .stApp {{
            background-color: {background} !important;
        }}

        /* Sidebar */
        [data-testid="stSidebar"] {{
            background-color: {secondary_bg} !important;
            border-right: 1px solid {primary};
            box-shadow: 5px 0 15px -5px {primary}40; /* Neon Glow */
        }}
        [data-testid="stSidebar"] * {{
            color: #E2E8F0 !important;
        }}
        
        /* Logo Adjustment - Neon Revival */
        [data-testid="stSidebar"] img {{
            filter: brightness(1.2) contrast(1.1);
        }}

        /* Buttons */
        div.stButton > button {{
            background-color: transparent !important;
            color: {primary} !important;
            border: 1px solid {primary} !important;
            box-shadow: 0 0 5px {primary}40;
            transition: all 0.3s ease;
        }}
        div.stButton > button:hover {{
            background-color: {primary} !important;
            color: white !important;
            box-shadow: 0 0 15px {primary}80;
        }}

        /* Metrics */
        [data-testid="stMetricValue"] {{
            color: {primary} !important;
            text-shadow: 0 0 10px {primary}80; /* Neon Text Glow */
        }}

        /* Titles/Headers */
        h1, h2, h3 {{
            color: white !important;
        }}
        
        /* Links */
        a {{
            color: {primary} !important;
            text-decoration: none;
        }}
        a:hover {{
            text-shadow: 0 0 5px {primary};
        }}
        
        /* Nexus Card (HTML Component) */
        .nexus-card {{
            background-color: var(--bg-card);
            border: 1px solid #333;
            border-radius: 12px;
            padding: 15px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        }}
        .nexus-title {{
            color: #94A3B8;
            font-size: 0.9em;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        .nexus-value {{
            font-size: 1.8em;
            font-weight: bold;
            color: #FFF;
            margin: 5px 0;
        }}

        /* Sync Badge */
        .sync-container {{
            display: flex;
            align-items: center;
            gap: 8px;
            margin-bottom: 20px;
            margin-top: -10px;
        }}

        .sync-badge {{
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(4px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 20px;
            padding: 4px 12px;
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 0.75rem;
            color: #94A3B8;
        }}

        .pulse-dot {{
            width: 8px;
            height: 8px;
            background-color: {success};
            border-radius: 50%;
            box-shadow: 0 0 10px {success};
            animation: pulse 2s infinite;
        }}

        @keyframes pulse {{
            0% {{ transform: scale(0.95); opacity: 0.5; box-shadow: 0 0 0 0 {success}80; }}
            70% {{ transform: scale(1); opacity: 1; box-shadow: 0 0 0 6px {success}00; }}
            100% {{ transform: scale(0.95); opacity: 0.5; box-shadow: 0 0 0 0 {success}00; }}
        }}
        
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
