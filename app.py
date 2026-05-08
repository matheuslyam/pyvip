import streamlit as st
import pandas as pd
import modules.charts as charts
from streamlit_option_menu import option_menu
from datetime import datetime, timedelta
import time

# Nossos módulos
import modules.config_manager as cm
# import modules.style_utils as style_utils # DEPRECATED due to import weirdness
import modules.theme_utils as theme_utils
import modules.mock_data as mock
import modules.utils as utils
import modules.ui_loader as ui_loader
from domain.database import SessionLocal
from domain.models import PlatformEnum
from services.analytics_service import AnalyticsService
from services.marketing_importer import MarketingImporter
from modules.security_utils import encrypt_value

# 1. Carrega Configuração do Tenant
config_manager = cm.ConfigManager()
tenant_config = config_manager.config or {}

# 2. Configuração da Página
st.set_page_config(
    page_title=tenant_config.get("display_name", "Dashboard"),
    page_icon="⚡", 
    layout="wide"
)

# 0. LOADER
ui_loader.render_custom_loader()

# 3. Injeta Neon Revival (theme_utils new module)
theme_utils.inject_neon_theme()

# 4. Carregamento de Dados (Cache para performance)
# 4. Carregamento de Dados (Cache para performance)
def get_analytics_service():
    db = SessionLocal()
    return AnalyticsService(db)

@st.cache_data(ttl=300)
def load_data(tenant_id):
    # Instantiate service inside (or pass it? Cannot pass non-hashable DB connection to cache)
    # So we create a new session just for this read
    service = get_analytics_service()
    
    # Define range (Fixed 60 days window for "all available data" context)
    end_date = datetime.today().date()
    start_date = end_date - timedelta(days=60)
    
    # Sales (Still Mock for now as per requirements)
    # Sales (Mock vs Real Logic)
    # The user wants "Professional Vacuum": If we have Ads data (Conversations), 
    # we should use that for the upper funnel and Zero for the bottom funnel (Sales),
    # instead of `mock.get_sales_data` which returns fake revenue.
    
    # Ads (Source of Truth for Impressions/Clicks/Conversations)
    ads = service.get_performance_data(tenant_id, start_date, end_date)
    
    # Construct Sales Data based on Ads Data present
    # Construct Sales Data based on Ads Data present
    # Defensive check for 'Source' column
    has_source = 'Source' in ads.columns
    is_not_mock = not ads.empty and has_source and ads['Source'].iloc[0] != 'Mock'
    
    if is_not_mock:
        # Create a "Vacuum" DataFrame for Sales
        # We need a structure compatible with df_sales:
        # Date, Revenue, Orders, Conversion_Rate, New_Customers
        
        # Group ads by date to align timeline
        ads_daily = ads.groupby('Date', as_index=False).sum(numeric_only=True)
        
        sales = pd.DataFrame({
            'Date': ads_daily['Date'],
            'Revenue': 0.0,
            'Orders': 0,
            'Conversion_Rate': 0.0,
            'New_Customers': 0,
            'Recurring_Customers': 0
        })

    else:
        # Fallback: RETURN EMPTY SALES (Zeroed)
        # User requested: "Nao quero dados nenhum... quero ele zerado"
        sales = pd.DataFrame(columns=[
            'Date', 'Revenue', 'Orders', 'Conversion_Rate', 
            'New_Customers', 'Recurring_Customers'
        ])
    
    return sales, ads

df_sales_raw, df_ads_raw = load_data(config_manager.tenant_id)

# --- SIDEBAR (Navegação & Filtros Globais) ---
with st.sidebar:
    # Mostra Logo se existir, senão mostra Texto
    if config_manager.logo_url:
        st.image(config_manager.logo_url, use_container_width=True)
    else:
        st.markdown(f"## {config_manager.display_name}")
    
    # Global Date Filter
    st.markdown("### 📅 Filtro Global")
    today = datetime.today()
    default_start = today - timedelta(days=30)
    
    date_range = st.date_input(
        "Período de Análise",
        value=(default_start, today),
        max_value=today,
        format="DD/MM/YYYY"
    )
    
    st.markdown("---")
    
    # --- INTEGRAÇÕES ---
    with st.expander("🔌 Conexões (Admin)"):
        # Select Platform
        platform_opt = st.radio("Plataforma", ["Facebook Ads", "Google Sheets", "CSV Import (Manual)"], horizontal=True)
        
        # Helper to get current DB status
        db_local = SessionLocal()
        svc_local = AnalyticsService(db_local)
        
        if platform_opt == "Facebook Ads":
            st.caption("Conectar via API Graph (Token)")
            current_integ = svc_local.get_integration(config_manager.tenant_id, PlatformEnum.FB)
            default_acc = current_integ.ad_account_id if current_integ else ""
            
            with st.form("fb_integration_form"):
                fb_acc_id = st.text_input("Ad Account ID (act_...)", value=default_acc)
                fb_token = st.text_input("Access Token", type="password", placeholder="Manter atual" if current_integ else "")
                submitted = st.form_submit_button("Salvar & Sincronizar (FB)")
                
                if submitted:
                    if not fb_acc_id:
                        st.error("Account ID obrigatorio.")
                    else:
                        try:
                            final_token = fb_token
                            if not final_token and current_integ:
                                final_token = current_integ.access_token 
                            elif not final_token:
                                st.error("Token obrigatorio.")
                                st.stop()
                            else:
                                final_token = encrypt_value(final_token) or ""
                                
                            integ = svc_local.create_or_update_integration(config_manager.tenant_id, fb_acc_id, final_token, PlatformEnum.FB)
                            with st.spinner("Sincronizando FB..."):
                                success, msg = svc_local.sync_facebook_data(integ)
                                if success:
                                    st.success(msg)
                                    time.sleep(1)
                                    st.cache_data.clear()
                                    st.rerun()
                                else:
                                    st.error(msg)
                        except Exception as e:
                            st.error(str(e))

        elif platform_opt == "Google Sheets":
            st.caption("Conectar via Planilha Pública (CSV)")
            st.info("Colunas esperadas: Date, Campaign, Spend, Impressions, Clicks")
            
            current_integ = svc_local.get_integration(config_manager.tenant_id, PlatformEnum.GSHEETS)
            # URL is stored in access_token (encrypted)
            # We don't show the url back for security/simplicity? Or we show a placeholder?
            # Let's show empty or placeholder.
            
            with st.form("gs_integration_form"):
                sheet_url = st.text_input("Link Público (CSV/Export)", placeholder="https://docs.google.com/.../export?format=csv")
                submitted = st.form_submit_button("Salvar & Sincronizar (Sheets)")
                
                if submitted:
                    if not sheet_url:
                        st.error("URL é obrigatória.")
                    else:
                        try:
                            # Encrypt URL to store in access_token field
                            final_token = encrypt_value(sheet_url) or ""
                            # Ad Account ID can be "SHEET"
                            integ = svc_local.create_or_update_integration(config_manager.tenant_id, "SHEET", final_token, PlatformEnum.GSHEETS)
                            
                            with st.spinner("Lendo Planilha..."):
                                success, msg = svc_local.sync_google_sheets(integ)
                                if success:
                                    st.success(msg)
                                    time.sleep(1)
                                    st.cache_data.clear()
                                    st.rerun()
                                else:
                                    st.error(msg)
                        except Exception as e:
                            st.error(str(e))
                            
        else: # CSV Import
            st.caption("Importar Exportação do Gerenciador de Anúncios")
            st.info("Formato: Dia, Nome da campanha, Valor usado (BRL), Impressões, Cliques no link únicos, Resultados")
            
            uploaded_file = st.file_uploader("Escolha o arquivo CSV", type=['csv'])
            
            if uploaded_file is not None:
                if st.button("Processar Arquivo"):
                    try:
                        importer = MarketingImporter(db_local)
                        count, error = importer.process_csv(uploaded_file, config_manager.tenant_id)
                        
                        if error:
                            st.error(f"Erro no processamento: {error}")
                        else:
                            st.success(f"Sucesso! {count} registros importados/atualizados.")
                            time.sleep(1)
                            st.cache_data.clear()
                            st.rerun()
                            
                    except Exception as e:
                        st.error(f"Erro crítico: {str(e)}")
                            
        db_local.close()
    
    st.markdown("---")
    
    selected = option_menu(
        menu_title=None,
        options=["Visão Geral", "Marketing Ads", "Creative Lab", "Vendas"],
        icons=["bar-chart-fill", "facebook", "camera-reels-fill", "cart-fill"],
        default_index=0,
        styles={
            "container": {"padding": "5px", "background-color": "rgba(255,255,255,0.05)"},
            "icon": {"color": "#A855F7", "font-size": "20px"}, 
            "nav-link": {"font-size": "16px", "text-align": "left", "margin": "5px", "--hover-color": "rgba(255,255,255,0.1)"},
            "nav-link-selected": {"background-color": "#A855F744"}, # Semi-transparent Purple
        }
    )
    st.markdown("---")
    st.info(f"🏢 **Tenant:** {config_manager.display_name}")

# --- FILTRAGEM DE DADOS GLOBAL ---
# Garante que temos start e end (o date_input pode retornar apenas um valor enquanto seleciona)
if len(date_range) == 2:
    start_date, end_date = date_range
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)
    
    # Máscara de datas
    mask_sales = (df_sales_raw['Date'] >= start_date) & (df_sales_raw['Date'] <= end_date)
    mask_ads = (df_ads_raw['Date'] >= start_date) & (df_ads_raw['Date'] <= end_date)
    
    df_sales = df_sales_raw.loc[mask_sales]
    df_ads = df_ads_raw.loc[mask_ads]
else:
    df_sales = df_sales_raw
    df_ads = df_ads_raw

# --- FUNÇÃO VISUAL DOS CARDS ---
def display_kpi(title, value, delta, sub_label="vs mês anterior"):
    """
    Renderiza o card HTML.
    Lógica de cor: Se delta conter '-', é vermelho (exceto se for CPC/Custo).
    """
    # Lógica simples de cor (pode ser invertida para métricas de custo)
    is_positive = "+" in str(delta)
    color = "var(--brand-primary)" if is_positive else "var(--brand-alert)"
    
    html = f"""
    <div class="nexus-card">
        <div class="nexus-title">{title}</div>
        <div class="nexus-value" style="text-shadow: 0 0 15px {color}44;">{value}</div>
        <div class="nexus-delta" style="color: {color};">
            {delta} <span style="color: #666; font-size: 0.8em;">{sub_label}</span>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# --- PÁGINA: VISÃO GERAL ---
if selected == "Visão Geral":
    col_title, col_sync = st.columns([1, 1])
    with col_title:
        st.markdown("## 🚀 Performance Global")
    
    # Get last sync info
    svc_sync = get_analytics_service()
    last_sync = svc_sync.get_last_sync_info(config_manager.tenant_id)
    svc_sync.db.close()
    
    if last_sync:
        try:
            import pytz
            local_tz = pytz.timezone('America/Sao_Paulo')
            if last_sync.tzinfo is None:
                last_sync = pytz.utc.localize(last_sync)
            last_sync_local = last_sync.astimezone(local_tz)
            local_today = datetime.now(local_tz).date()
        except ImportError:
            last_sync_local = last_sync
            local_today = datetime.today().date()
            
        sync_time_str = last_sync_local.strftime("%d/%m/%Y às %H:%M")
        
        # Check if today
        if last_sync_local.date() == local_today:
            sync_time_str = f"Hoje, às {last_sync_local.strftime('%H:%M')}"
            
        st.markdown(f"""
            <div class="sync-container">
                <div class="sync-badge">
                    <div class="pulse-dot"></div>
                    Sincronização: {sync_time_str}
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    # Cálculos Reais baseados no Mock Data (Filtrado)
    total_rev = df_sales['Revenue'].sum()
    total_spend = df_ads['Spend'].sum()
    roas_medio = utils.safe_div(df_ads['Revenue'].sum(), df_ads['Spend'].sum())
    # roas_medio agora calculado pelo total, mais preciso que média das médias
    
    conversion = df_sales['Conversion_Rate'].mean() * 100
    
    if df_sales.empty:
        st.warning("⚠️ Sem dados para o período selecionado.")
    else:
        # Grid de KPIs
        c1, c2, c3, c4 = st.columns(4)
        
        with c1:
            display_kpi("Investimento Ads", utils.format_currency_br(total_spend), "+5.2%") # Swapped Order
        with c2:
            # Conversions (Results)
            total_conversions = int(df_ads['Conversions'].sum()) if 'Conversions' in df_ads.columns else 0
            display_kpi("Resultados", f"{total_conversions}", "Conversões")
            
        with c3:
            # CPR
            avg_cpr = utils.safe_div(total_spend, total_conversions) if total_conversions > 0 else 0.0
            display_kpi("Custo p/ Res.", utils.format_currency_br(avg_cpr), "Média")
            
        with c4:
             display_kpi("Taxa Conversão", utils.format_percent_br(conversion), "-0.1%")

        st.markdown("---")

        # Layout de Gráficos: Uma linha com 2 colunas (2/3 e 1/3)
        g_col1, g_col2 = st.columns([2, 1])

        with g_col1:
            # Gráfico Principal (Timeline)
            # CRÍTICO: Aggregar dados de ads por dia para o gráfico de linha funcionar com o merge
            df_ads_daily = df_ads.groupby('Date', as_index=False)['Spend'].sum()
            
            fig_timeline = charts.plot_revenue_vs_spend(df_sales, df_ads_daily)
            st.plotly_chart(fig_timeline, use_container_width=True)

        with g_col2:
            # Gráfico Secundário (Dispersão/Bolhas)
            # Aqui podemos usar os dados granulares para ver dispersão das criativos/ads
            fig_scatter = charts.plot_ad_channel_performance(df_ads)
            st.plotly_chart(fig_scatter, use_container_width=True)

        # Tabela de Dados Recentes
        st.markdown("### 📋 Últimas Transações")
        st.dataframe(
            df_sales.sort_values("Date", ascending=False).head(5).assign(
                Date=lambda x: x['Date'].apply(utils.format_date_br),
                Revenue=lambda x: x['Revenue'].apply(utils.format_currency_br),
                Conversion_Rate=lambda x: (x['Conversion_Rate'] * 100).apply(utils.format_percent_br)
            ).rename(columns={
                'Date': 'Data/Hora',
                'Revenue': 'Receita',
                'Orders': 'Pedidos',
                'Conversion_Rate': 'Taxa de Conv.',
                'New_Customers': 'Novos Clientes',
                'Recurring_Customers': 'Recorrência'
            })[['Data/Hora', 'Receita', 'Pedidos', 'Taxa de Conv.', 'Novos Clientes', 'Recorrência']],
            use_container_width=True,
            hide_index=True
        )


def render_marketing_ads_view(df_ads):
    """
    Renderiza a visão detalhada de Marketing Ads.
    """
    st.markdown("## 📣 Marketing Ads")
    
    if df_ads.empty:
        st.warning("⚠️ Sem dados de anúncios para o período selecionado.")
        return

    # --- 1. KPIs Agregados (User Requested Schema) ---
    # Somatórios
    total_spend = df_ads['Spend'].sum()
    total_impressions = df_ads['Impressions'].sum()
    total_link_clicks = df_ads['Link_Clicks'].sum()
    
    # Novas Métricas
    total_reach = df_ads['Reach'].sum() if 'Reach' in df_ads.columns else 0
    total_unique_clicks = df_ads['Unique_Clicks'].sum() if 'Unique_Clicks' in df_ads.columns else 0
    total_conversions = int(df_ads['Conversions'].sum()) if 'Conversions' in df_ads.columns else 0
    
    # Cálculos Médios / Derivados
    # CPM: Cost per 1000 Impressions
    avg_cpm = utils.safe_div(total_spend, total_impressions) * 1000
    
    # CPR: Custo por Resultado
    utils.safe_div(total_spend, total_conversions) if total_conversions > 0 else 0.0
    
    # Frequência: Impressions / Reach (Approximation based on sums)
    utils.safe_div(total_impressions, total_reach)
    
    # CPC (Link): Spend / Link Clicks
    avg_cpc_link = utils.safe_div(total_spend, total_link_clicks)
    
    # Unique CTR: Unique Clicks / Reach
    unique_ctr = utils.safe_div(total_unique_clicks, total_reach) * 100
    
    # --- Layout Grid ---
    # User Request: "MARKETING ADS > Impressões, CPM, Cliques Link Ún., CTR Único (Link), CPC (Link)"
    
    k1, k2, k3, k4, k5 = st.columns(5)
    
    with k1: 
        display_kpi("Impressões", utils.format_int_br(total_impressions), "Exibições")
    with k2: 
        display_kpi("CPM", utils.format_currency_br(avg_cpm), "Custo/1k Impr")
    with k3: 
        display_kpi("Cliques Link Ún.", utils.format_int_br(total_unique_clicks), "Visitantes Ún.")
    with k4: 
        display_kpi("CTR Único (Link)", utils.format_percent_br(unique_ctr), "Taxa de Clique")
    with k5: 
        display_kpi("CPC (Link)", utils.format_currency_br(avg_cpc_link), "Custo p/ Clique")

        
    st.markdown("---")
    
    # --- 2. Visuais (Gráfico + Tabela) ---
    c_chart, c_table = st.columns([1, 1])
    
    with c_chart:
        # Gráfico de Barras (Spend x Campaign)
        fig_campaign = charts.plot_campaign_performance(df_ads)
        st.plotly_chart(fig_campaign, use_container_width=True)
        
    with c_table:
        st.markdown("### 📋 Detalhe Granular")
        
        # Handle missing AdSet
        if 'AdSet_Name' not in df_ads.columns:
            df_ads['AdSet_Name'] = 'Agregado'
        else:
            df_ads['AdSet_Name'] = df_ads['AdSet_Name'].fillna('Agregado')

        # Custom GroupBy for the specific table columns
        df_table = df_ads.groupby(['Campaign_Name', 'AdSet_Name'], as_index=False).agg({
            'Spend': 'sum',
            'Impressions': 'sum',
            'Link_Clicks': 'sum', # User "Real Data" = 510 = Link Clicks (not Unique)
            'Revenue': 'sum'
        })
        
        # Calculated Columns
        # ROAS = Revenue / Spend
        df_table['ROAS'] = df_table.apply(lambda x: utils.safe_div(x['Revenue'], x['Spend']), axis=1)
        
        # CTR = Link Clicks / Impressions (Matching the 1.66% "Real Data" request logic)
        df_table['CTR'] = df_table.apply(lambda x: utils.safe_div(x['Link_Clicks'], x['Impressions']) * 100, axis=1)
        
        # Ordena por Investimento
        df_table = df_table.sort_values('Spend', ascending=False)
        
        # Select and Rename Columns STRICTLY as requested
        # "Campanha, Conjunto, Investimento, Impressões, Cliques, Receita, ROAS, CTR"
        df_table = df_table[[
            'Campaign_Name', 'AdSet_Name', 'Spend', 'Impressions', 
            'Link_Clicks', 'Revenue', 'ROAS', 'CTR'
        ]]
        
        df_table.columns = [
            'Campanha', 'Conjunto', 'Investimento', 'Impressões', 
            'Cliques', 'Receita', 'ROAS', 'CTR'
        ]
        
        # --- Total Row Calculation ---
        total_invest = df_table['Investimento'].sum()
        total_imps = df_table['Impressões'].sum()
        total_clicks = df_table['Cliques'].sum()
        total_rev = df_table['Receita'].sum()
        
        total_roas = utils.safe_div(total_rev, total_invest)
        total_ctr = utils.safe_div(total_clicks, total_imps) * 100
        
        # Append Total Row
        new_row = pd.DataFrame([{
            'Campanha': 'TOTAL',
            'Conjunto': '-',
            'Investimento': total_invest,
            'Impressões': total_imps,
            'Cliques': total_clicks,
            'Receita': total_rev,
            'ROAS': total_roas,
            'CTR': total_ctr
        }])
        
        df_final = pd.concat([df_table, new_row], ignore_index=True)

        # STYLER PATTERN
        styler = df_final.style.format({
            'Investimento': utils.format_currency_br,
            'Impressões': utils.format_int_br,
            'Cliques': utils.format_int_br,
            'Receita': utils.format_currency_br,
            'ROAS': lambda x: f"{x:.2f}x".replace(".", ","),
            'CTR': utils.format_percent_br
        })
        
        # Style Total Row (Last Row) to be Bold/Highlighted
        # Using apply to style rows
        def style_total_row(row):
            if row.name == len(df_final) - 1:
                return ['font-weight: bold; background-color: rgba(255, 255, 255, 0.1); border-top: 2px solid #666;'] * len(row)
            return [''] * len(row)
            
        styler.apply(style_total_row, axis=1)
        
        # Visual Progress Bars (Neon Colors)
        # Note: Bars will scale to the Total, making others small. 
        # But for 'Investimento' and 'Impressões' comparison amongst rows, maybe exclude Total?
        # Let's keep it simple for now, user asked for "panorama do totais"
        styler.bar(subset=['Investimento'], color='#00F5FF', vmin=0) 
        styler.bar(subset=['Impressões'], color='#9D50FF', vmin=0)

        st.dataframe(
            styler,
            use_container_width=True,
            hide_index=True
        )


def render_creative_lab_view(df_ads):
    """
    Renderiza o laboratório criativo com análise de Formatos e Unicórnios.
    """
    st.markdown("## 🎨 Creative Lab")
    
    if df_ads.empty:
        st.warning("⚠️ Sem dados para o período.")
        return

    # --- 1. Processamento de Dados (Parsing) ---
    df_creative = df_ads.copy()
    
    # Extrai formato pelo nome (Img_ vs Vid_)
    def get_format(name):
        if name.startswith("Img"):
            return "Imagem"
        if name.startswith("Vid"):
            return "Vídeo"
        return "Desconhecido"
    
    df_creative['Format'] = df_creative['Creative_Name'].apply(get_format)
    
    # Agrega por Criativo (para Scatter e Listas)
    df_grouped_creative = df_creative.groupby(['Creative_Name', 'Format'], as_index=False).agg({
        'Spend': 'sum',
        'Impressions': 'sum',
        'Clicks': 'sum',
        'Revenue': 'sum'
    })
    
    # Métricas Calculadas
    df_grouped_creative['ROAS'] = df_grouped_creative.apply(lambda x: utils.safe_div(x['Revenue'], x['Spend']), axis=1).round(2)
    df_grouped_creative['CTR'] = df_grouped_creative.apply(lambda x: utils.safe_div(x['Clicks'], x['Impressions']) * 100, axis=1).round(2)
    
    # Agrega por Formato (para Donut)
    df_grouped_format = df_grouped_creative.groupby('Format', as_index=False).agg({'Revenue': 'sum'})

    # --- 2. Visuais Principais ---
    c_donut, c_scatter = st.columns([1, 2])
    
    with c_donut:
        # Batalha de Formatos
        fig_donut = charts.plot_format_battle(df_grouped_format)
        st.plotly_chart(fig_donut, use_container_width=True)
        
        # Mini-KPIs de Formato
        st.markdown("##### 🆚 Vencedor por Receita")
        if not df_grouped_format.empty:
            winner = df_grouped_format.sort_values('Revenue', ascending=False).iloc[0]
            st.success(f"🏆 **{winner['Format']}** ({utils.format_currency_br(winner['Revenue'])})")

    with c_scatter:
        # Matriz Criativa
        fig_scatter = charts.plot_creative_matrix(df_grouped_creative)
        st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown("---")

    # --- 3. Listas de Ação (Unicorns vs Zombies) ---
    st.markdown("### 🏹 Análise de Performance")
    
    # Filtrar criativos com spend relevante (> R$ 100) para evitar ruído
    df_active = df_grouped_creative[df_grouped_creative['Spend'] > 100]
    
    if df_active.empty:
        st.info("ℹ️ Poucos dados de gasto para gerar listas de 'Melhores' e 'Piores'.")
    else:
        c_best, c_worst = st.columns(2)
        
        with c_best:
            st.markdown("#### 🦄 Unicórnios (Top 3 ROAS)")
            top_creatives = df_active.sort_values('ROAS', ascending=False).head(3)
            for _, row in top_creatives.iterrows():
                clean_name = utils.clean_creative_name(row['Creative_Name'])
                st.markdown(f"""
                <div style='background-color: rgba(0, 243, 255, 0.1); padding: 10px; border-radius: 5px; margin-bottom: 10px; border-left: 3px solid #00F3FF;'>
                    <strong>{clean_name}</strong> ({row['Format']})<br>
                    <span style='color: #00F3FF; font-size: 1.2em;'>ROAS {row['ROAS']}x</span> | Invest. {utils.format_currency_br(row['Spend'])}
                </div>
                """, unsafe_allow_html=True)

        with c_worst:
            st.markdown("#### 🧟 Zumbis (Top 3 Spend com Baixo ROAS)")
            # Piores ROAS, mas ordenados por quem gastou mais (para matar o prejuízo)
            # Logica: Pega os 50% piores roas, e desses, pega os 3 maiores spends
            median_roas = df_active['ROAS'].median()
            low_roas_df = df_active[df_active['ROAS'] <= median_roas]
            zombies = low_roas_df.sort_values('Spend', ascending=False).head(3)
            
            for _, row in zombies.iterrows():
                clean_name = utils.clean_creative_name(row['Creative_Name'])
                st.markdown(f"""
                <div style='background-color: rgba(255, 0, 85, 0.1); padding: 10px; border-radius: 5px; margin-bottom: 10px; border-left: 3px solid #FF0055;'>
                    <strong>{clean_name}</strong> ({row['Format']})<br>
                    <span style='color: #FF0055; font-size: 1.2em;'>ROAS {row['ROAS']}x</span> | Invest. {utils.format_currency_br(row['Spend'])}
                </div>
                """, unsafe_allow_html=True)



def render_sales_view(df_sales, df_ads):
    """
    Renderiza a visão de Vendas (Funil, Pagamentos, Heatmap).
    """
    st.markdown("## 🛒 Análise de Vendas")
    
    if df_sales.empty:
        st.warning("⚠️ Sem dados de vendas para o período.")
        return

    # --- 1. Dados KPIs ---
    total_rev = df_sales['Revenue'].sum()
    total_orders = df_sales['Orders'].sum()
    aov = utils.safe_div(total_rev, total_orders)
    avg_conversion = df_sales['Conversion_Rate'].mean() * 100
    
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        display_kpi("Receita Total", utils.format_currency_br(total_rev), "Período Selecionado")
    with k2:
        display_kpi("Pedidos", f"{total_orders}", "Total Transações")
    with k3:
        display_kpi("Ticket Médio (AOV)", utils.format_currency_br(aov), "Receita / Pedidos")
    with k4:
        display_kpi("Taxa Conversão", utils.format_percent_br(avg_conversion), "Média do Período")

    st.markdown("---")

    # --- 2. Funil e Pagamentos ---
    # Construct Funnel from REAL data if available
    # Funnel: Impressions -> Clicks -> Results (Conversations) -> Sales (0)
    
    total_impressions = df_ads['Impressions'].sum() if not df_ads.empty else 0
    total_clicks = df_ads['Clicks'].sum() if not df_ads.empty else 0
    total_conversations = df_ads['Conversions'].sum() if not df_ads.empty and 'Conversions' in df_ads.columns else 0
    total_sales = df_sales['Orders'].sum()
    
    funnel_data = pd.DataFrame([
        dict(Stage='Impressões', Value=total_impressions),
        dict(Stage='Cliques', Value=total_clicks),
        dict(Stage='Conversas', Value=total_conversations),
        dict(Stage='Vendas', Value=total_sales)
    ])
    
    c_funnel, c_payment = st.columns([3, 2])
    
    with c_funnel:
        st.markdown("### 🔻 Funil de Conversão")
        fig_funnel = charts.plot_sales_funnel(funnel_data) # Ensure charts.py accepts this DF structure
        st.plotly_chart(fig_funnel, use_container_width=True)
        
    with c_payment:
        st.markdown("### 💳 Meios de Pagamento")
        if total_sales == 0:
            st.info("ℹ️ Aguardando primeira venda para gerar mix de pagamentos.")
        else:
            df_payment = mock.get_payment_mix()
            fig_payment = charts.plot_payment_mix(df_payment)
            st.plotly_chart(fig_payment, use_container_width=True)
        
    st.markdown("---")

    # --- 3. Heatmap de Horários ---
    st.markdown("### 🔥 Mapa de Calor: Horário Nobre")
    st.markdown("Identifique os melhores horários para escalar anúncios ou lançar ofertas.")
    
    df_hourly = mock.get_hourly_sales()
    fig_heatmap = charts.plot_sales_heatmap(df_hourly)
    st.plotly_chart(fig_heatmap, use_container_width=True)
    

# --- OUTRAS TABS ---
if selected == "Marketing Ads":
    render_marketing_ads_view(df_ads)

elif selected == "Creative Lab":
    render_creative_lab_view(df_ads)

elif selected == "Vendas":
    render_sales_view(df_sales, df_ads)


