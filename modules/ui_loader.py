import streamlit as st
import streamlit.components.v1 as components

def render_custom_loader():
    """
    Injeta CSS e HTML para substituir o loader padrão do Streamlit
    por uma animação personalizada "The Drawing G" (Neon).
    """
    
    # 1. Esconde o loader nativo ("Running...")
    st.markdown("""
        <style>
            div[data-testid="stStatusWidget"] {
                visibility: hidden;
                height: 0%;
                position: fixed;
            }
        </style>
    """, unsafe_allow_html=True)

    # 2. Injeta o Loader no PARENT DOM via JS
    # Precisamos injetar os elementos direto no window.parent.document.body
    # para sair do iframe do Streamlit Component e ficar visível na tela toda.
    
    js = """
    <script>
    (function() {
        const doc = window.parent.document;
        
        // Evita criar duplicados se o script rodar de novo
        if (doc.getElementById('custom-loader-overlay')) {
            return;
        }
        
        // CSS Style
        const style = doc.createElement('style');
        style.innerHTML = `
            .custom-loader-overlay {
                position: fixed;
                top: 20px;
                right: 20px;
                z-index: 9999999;
                display: flex;
                align-items: center;
                gap: 10px;
                pointer-events: none;
                transition: opacity 0.3s ease;
                opacity: 0; /* Começa invisível, lógica JS mostra */
            }
            
            .loader-text {
                font-family: 'Inter', sans-serif;
                font-size: 12px;
                color: #D9FF41;
                letter-spacing: 2px;
                text-transform: uppercase;
                animation: blink 1.5s infinite;
                font-weight: 600;
                text-shadow: 0 0 10px rgba(217, 255, 65, 0.4);
            }
            
            @keyframes blink {
                0%, 100% { opacity: 1; }
                50% { opacity: 0.5; }
            }
            
            .growing-g-svg {
                width: 40px;
                height: 40px;
                filter: drop-shadow(0 0 5px #D9FF41);
            }
            
            .g-path {
                fill: none;
                stroke: #D9FF41;
                stroke-width: 3;
                stroke-linecap: round;
                stroke-dasharray: 200;
                stroke-dashoffset: 200;
                animation: draw 2s linear infinite;
            }
            
            @keyframes draw {
                0% { stroke-dashoffset: 200; }
                50% { stroke-dashoffset: 0; }
                100% { stroke-dashoffset: -200; }
            }
        `;
        doc.head.appendChild(style);
        
        // HTML Structure
        const container = doc.createElement('div');
        container.id = 'custom-loader-overlay';
        container.className = 'custom-loader-overlay';
        container.innerHTML = `
            <div class="loader-text">CRESCENDO DADOS...</div>
            <svg class="growing-g-svg" viewBox="0 0 100 100">
                <path class="g-path" d="M 65 40 A 15 15 0 1 1 35 40 A 15 15 0 0 1 65 40 V 65 A 12 12 0 0 1 40 77" />
            </svg>
        `;
        doc.body.appendChild(container);
        
        // Lógica de Monitoramento (Loop)
        setInterval(() => {
            const nativeWidget = doc.querySelector('div[data-testid="stStatusWidget"]');
            const myLoader = doc.getElementById('custom-loader-overlay');
            
            if (nativeWidget && myLoader) {
                // Se o widget nativo tem filhos (indicando atividade), mostramos o nosso
                if (nativeWidget.childNodes.length > 0) {
                     myLoader.style.opacity = '1';
                } else {
                     myLoader.style.opacity = '0';
                }
            }
        }, 100);
        
    })();
    </script>
    """
    
    components.html(js, height=0, width=0)
