import streamlit as st

def inject_custom_css():
    st.markdown("""
    <style>
        /* --- NEON OBSIDIAN SYSTEM --- */
        :root {
            --brand-primary: #00F3FF;
            --brand-secondary: #7000FF;
            --brand-alert: #FF0055;
            --bg-canvas: #050505;
            --bg-card: #0A0A0A;
            --card-border: 1px solid rgba(255, 255, 255, 0.08);
            --text-main: #E5E5E5;
            --text-muted: #6B7280;
        }

        /* Scanline Background */
        .stApp {
            background-color: var(--bg-canvas);
            background-image: linear-gradient(rgba(18, 16, 16, 0) 50%, rgba(0, 0, 0, 0.25) 50%), linear-gradient(90deg, rgba(255, 0, 0, 0.06), rgba(0, 255, 0, 0.02), rgba(0, 0, 255, 0.06));
            background-size: 100% 4px, 6px 100%;
        }
        
        /* Ajuste fino de container */
        .block-container { padding-top: 2rem; padding-bottom: 2rem; }
        
        /* Cards Personalizados */
        .nexus-card {
            background: var(--bg-card);
            border: var(--card-border);
            border-radius: 6px;
            padding: 20px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            margin-bottom: 1rem;
            position: relative;
        }
        .nexus-card::before {
            content: ''; position: absolute; top: 0; left: 0; width: 100%; height: 1px;
            background: linear-gradient(90deg, transparent, var(--brand-primary), transparent);
            opacity: 0.8;
        }
        .nexus-title { color: var(--text-muted); font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px; }
        .nexus-value { color: var(--text-main); font-size: 2rem; font-weight: 700; line-height: 1.1; }
        .nexus-delta { font-size: 0.9rem; margin-top: 0.5rem; }
    </style>
    """, unsafe_allow_html=True)
