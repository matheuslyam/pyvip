import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# Neon Revival Palette
# Purple, Green, Blue, Pink
NEON_PALETTE = ["#A855F7", "#22C55E", "#3B82F6", "#FF006E"]

def apply_neon_theme(fig):
    """
    Aplica o tema Neon Revival (Dark/Cyberpunk).
    """
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#FFFFFF", family="Inter, sans-serif"),
        title_font=dict(size=18, color=NEON_PALETTE[0]),
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hoverlabel=dict(bgcolor="#1A1E26", bordercolor="#333", font_size=14, font_family="Inter, sans-serif")
    )
    # Grid discreto
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='#333333', zeroline=False)
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='#333333', zeroline=False)
    return fig

def plot_revenue_vs_spend(df_sales, df_ads):
    """
    Gráfico de Área: Receita vs Investimento
    """
    if df_sales.empty or df_ads.empty:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))
    
    df_s = df_sales.copy()
    df_a = df_ads.copy()
    
    df_s['Date_Str'] = df_s['Date'].dt.strftime('%Y-%m-%d')
    df_a['Date_Str'] = df_a['Date'].dt.strftime('%Y-%m-%d')
    
    df_merged = pd.merge(df_s, df_a, on='Date_Str', how='inner')
    
    fig = go.Figure()

    # Linha de Receita (Neon Green)
    fig.add_trace(go.Scatter(
        x=df_merged['Date_x'],
        y=df_merged['Revenue'],
        name='Receita',
        mode='lines',
        line=dict(color=NEON_PALETTE[0], width=3, shape='spline'), 
        stackgroup='one', 
        # fillcolor removido por enquanto para simplificar (ou usar cor solida com opacidade via rgba se implementado)
    ))

    # Linha de Investimento (Purple - Terciária, ou Cyan?) -> Usando Cyan para contraste bom
    # Spec pede: 1st Series (Main): Neon Green, 2nd: Cyan.
    fig.add_trace(go.Scatter(
        x=df_merged['Date_x'], 
        y=df_merged['Spend'],
        name='Investimento (Ads)',
        mode='lines',
        line=dict(color=NEON_PALETTE[1], width=3, shape='spline'),
    ))

    fig.update_layout(title="Evolução Financeira (30 Dias)")
    return apply_neon_theme(fig)

def plot_ad_channel_performance(df_ads):
    """
    Gráfico de Bolhas
    """
    if df_ads.empty:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))

    fig = px.scatter(
        df_ads, 
        x="Impressions", 
        y="Clicks", 
        size="Spend", 
        color="ROAS",
        color_continuous_scale=[NEON_PALETTE[3], NEON_PALETTE[2], NEON_PALETTE[0]], # Pink -> Purple -> Primary
        title="Dispersão de Campanhas (Bolha = Custo)",
        labels={
            "Impressions": "Impressões",
            "Clicks": "Cliques",
            "Spend": "Investimento",
            "ROAS": "ROAS"
        }
    )
    return apply_neon_theme(fig)

def plot_campaign_performance(df_ads):
    """
    Gráfico de Barras Horizontal
    """
    if df_ads.empty:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))

    df_grouped = df_ads.groupby('Campaign_Name', as_index=False).agg({
        'Spend': 'sum',
        'Revenue': 'sum'
    })
    
    df_grouped['ROAS'] = df_grouped.apply(lambda x: x['Revenue'] / x['Spend'] if x['Spend'] > 0 else 0, axis=1).round(2)
    
    fig = px.bar(
        df_grouped.sort_values("Spend", ascending=True),
        x="Spend",
        y="Campaign_Name",
        color="ROAS",
        orientation='h',
        title="Performance por Campanha (Cor = ROAS)",
        # Pink -> Purple -> Green (Melhor = Green)
        color_continuous_scale=[NEON_PALETTE[3], NEON_PALETTE[2], NEON_PALETTE[0]],
        text="Spend",
        labels={
            "Spend": "Investimento",
            "Campaign_Name": "Campanha",
            "ROAS": "ROAS"
        }
    )
    
    fig.update_traces(texttemplate='R$ %{text:.2s}', textposition='outside')
    return apply_neon_theme(fig)

def plot_format_battle(df_grouped_format):
    """
    Donut Chart: Revenue Share por Formato.
    """
    if df_grouped_format.empty or 'Revenue' not in df_grouped_format.columns:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))

    if 'Revenue' not in df_grouped_format.columns or 'Format' not in df_grouped_format.columns:
        return go.Figure()

    fig = px.pie(
        df_grouped_format,
        values='Revenue',
        names='Format',
        title='Batalha de Formatos (Share de Receita)',
        hole=0.6,
        color='Format',
        color_discrete_map={
            "Vídeo": NEON_PALETTE[2], 
            "Imagem": NEON_PALETTE[1], 
            "Desconhecido": "#333333"
        }
    )
    
    # Se receita total for 0, o gráfico fica vazio. Adicionar anotação.
    total_revenue = df_grouped_format['Revenue'].sum()
    if total_revenue == 0:
        fig.add_annotation(
            text="R$ 0,00",
            x=0.5, y=0.5,
            showarrow=False,
            font=dict(size=20, color="#666")
        )
        # Para garantir que apareça algo, poderiamos adicionar um trace invisivel ou cinza?
        # A melhor forma de "zerar" é mostrar um circulo cinza se vazio
        # Mas vamos testar apenas com o texto primeiro, pois o px.pie com 0s não gera setores.
        # Alternativa: Adicionar um trace dummy para fazer o anel cinza
        fig.add_trace(go.Pie(
            values=[1],
            labels=["Sem Receita"],
            marker=dict(colors=["#1A1E26"]),
            hole=0.6,
            hoverinfo="skip",
            textinfo="none",
            sort=False
        ))
        
    fig.update_traces(textinfo='percent+label')
    return apply_neon_theme(fig)

def plot_creative_matrix(df_creative):
    """
    Scatter Plot: CTR vs ROAS.
    """
    if df_creative.empty:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))

    fig = px.scatter(
        df_creative,
        x="CTR",
        y="ROAS",
        size="Spend",
        color="Format",
        hover_name="Creative_Name",
        title="Matriz Criativa (Tamanho = Investimento)",
        color_discrete_map={
            "Vídeo": NEON_PALETTE[2], 
            "Imagem": NEON_PALETTE[1], 
            "Desconhecido": "#666"
        },
        labels={
            "Spend": "Investimento",
            "CTR": "CTR (%)",
            "ROAS": "ROAS"
        }
    )
    
    avg_roas = df_creative['ROAS'].mean()
    avg_ctr = df_creative['CTR'].mean()
    
    fig.add_hline(y=avg_roas, line_dash="dot", line_color="#555", annotation_text="ROAS Médio")
    fig.add_vline(x=avg_ctr, line_dash="dot", line_color="#555", annotation_text="CTR Médio")
    
    return apply_neon_theme(fig)

def plot_sales_funnel(df_funnel):
    """
    Funnel Chart: Visualiza conversão por etapas.
    """
    if df_funnel.empty:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))

    # Mapeia nomes para PT-BR
    df_plot = df_funnel.copy()
    df_plot['Stage'] = df_plot['Stage'].replace({
        "Add to Cart": "Carrinho",
        "Checkout": "Pagamento",
        "Purchases": "Compras"
    })

    fig = go.Figure(go.Funnel(
        y=df_plot['Stage'],
        x=df_plot['Value'],
        textinfo="value+percent previous",
        # Green -> Cyan -> Purple -> Pink (Sequence)
        marker={"color": [NEON_PALETTE[0], NEON_PALETTE[1], NEON_PALETTE[2], NEON_PALETTE[3]]}
    ))
    fig.update_layout(title="Funil de Conversão")
    return apply_neon_theme(fig)

def plot_payment_mix(df_payment):
    """
    Donut Chart: Mix de Pagamentos.
    """
    if df_payment.empty:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))

    fig = px.pie(
        df_payment,
        values='Count',
        names='Method',
        hole=0.5,
        title='Mix de Pagamentos',
        color_discrete_sequence=NEON_PALETTE # Usa a sequencia do tema
    )
    fig.update_traces(textinfo='percent+label')
    return apply_neon_theme(fig)

def plot_sales_heatmap(df_hourly):
    """
    Density Heatmap: Vendas por Hora x Dia da Semana.
    """
    if df_hourly.empty:
        return go.Figure().add_annotation(text="Sem dados suficientes", showarrow=False, font=dict(size=20, color="#666"))

    day_order = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
    
    # Custom Gradient: Background (#141416) -> Neon Green (#D9FF41)
    laser_scale = [[0, '#141416'], [1, NEON_PALETTE[0]]]

    fig = px.density_heatmap(
        df_hourly,
        x="Hour",
        y="Day",
        z="Sales_Volume",
        nbinsx=24,
        category_orders={"Day": day_order},
        color_continuous_scale=laser_scale, # Efeito Laser
        title="Mapa de Calor de Vendas (Volume)",
        labels={
            "Day": "Dia da Semana",
            "Hour": "Hora",
            "Sales_Volume": "Volume de Vendas"
        }
    )
    
    fig.update_layout(xaxis_nticks=24)
    fig.update_xaxes(ticksuffix="h")
    return apply_neon_theme(fig)