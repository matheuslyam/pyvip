import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Fixando a seed para consistência visual
np.random.seed(42)
random.seed(42)

def get_sales_data(days=30):
    """Gera dados diários de vendas (Revenue, Orders, Customers)."""
    dates = [datetime.today() - timedelta(days=x) for x in range(days)]
    dates.sort()
    
    # Base aleatória
    orders = np.random.randint(20, 100, days)
    revenue = np.random.normal(5000, 1500, days).round(2)
    
    # Segmentação de Clientes (Novo)
    new_customers = (orders * np.random.uniform(0.6, 0.8, days)).astype(int)
    recurring = orders - new_customers
    
    data = {
        "Date": dates,
        "Revenue": revenue,
        "Orders": orders,
        "Conversion_Rate": np.random.uniform(0.01, 0.05, days), # Entre 1% e 5%
        "New_Customers": new_customers,
        "Recurring_Customers": recurring
    }
    
    df = pd.DataFrame(data)
    # Adiciona aleatoriedade para parecer real (dias ruins e bons)
    df.loc[df.index % 7 == 0, 'Revenue'] *= 1.5 # Picos semanais
    return df

def get_detailed_ads_data(days=30):
    """
    Gera dados granulares de anúncios (Campanha > AdSet > Criativo).
    Retorna multiplas linhas por dia.
    """
    dates = [datetime.today() - timedelta(days=x) for x in range(days)]
    dates.sort()
    
    rows = []
    
    campaigns = [
        ("Campanha_Escala_Fria", "Conv_Fria", ["Img_Lifestyle", "Vid_Depoimento", "Img_Produto"]),
        ("Campanha_Remarketing", "Conv_Quente", ["Vid_Beneficios", "Img_Oferta"]),
        ("Campanha_Teste_Criativo", "Teste_Aberto", ["Img_Conceito_A", "Vid_Conceito_B"])
    ]
    
    creatives = ["img_a.jpg", "vid_b.mp4", "carr_c.jpg", "img_d.png", "vid_e.mp4"]
    
    for date in dates:
        # Para cada data, gera dados para todas as campanhas
        for camp_name, adset_name, ads in campaigns:
            for ad_name in ads:
                # Métricas base
                spend = round(np.random.uniform(50, 500), 2)
                impressions = int(spend * np.random.uniform(10, 30))
                clicks = int(impressions * np.random.uniform(0.01, 0.03)) # CTR 1-3%
                
                # Funil
                lp_views = int(clicks * 0.8) # 80% view rate
                add_to_cart = int(lp_views * 0.15)
                init_checkout = int(add_to_cart * 0.6)
                purchases = int(init_checkout * np.random.uniform(0.3, 0.5))
                revenue = purchases * np.random.uniform(90, 150) # Ticket médio
                
                # Escolhe criativo
                creative_file = random.choice(creatives)
                
                rows.append({
                    "Date": date,
                    "Campaign_Name": camp_name,
                    "AdSet_Name": adset_name,
                    "Ad_Name": ad_name,     # Mantendo Ad_Name
                    "Creative_Name": ad_name, # Mapeando Ad_Name para Creative_Name também, conforme pedido
                    "Creative_Image": creative_file, # Mantendo para compatibilidade
                    "Spend": spend,
                    "Impressions": impressions,
                    "Clicks": clicks,
                    "CPC": round(spend / clicks, 2) if clicks > 0 else 0,
                    "CTR": round((clicks / impressions) * 100, 2) if impressions > 0 else 0,
                    "LP_Views": lp_views,
                    "Add_to_Cart": add_to_cart,
                    "Initiate_Checkout": init_checkout,
                    "Purchases": purchases,
                    "Revenue": round(revenue, 2),
                    "ROAS": round(revenue / spend, 2) if spend > 0 else 0
                })
                
    return pd.DataFrame(rows)

def get_funnel_data():
    """Genera dados estáticos do funil de conversão."""
    return pd.DataFrame([
        dict(Stage='Sessões', Value=50000),
        dict(Stage='Add to Cart', Value=12000),
        dict(Stage='Checkout', Value=6500),
        dict(Stage='Purchases', Value=3200)
    ])

def get_payment_mix():
    """Gera distribuição de meios de pagamento."""
    return pd.DataFrame([
        dict(Method='Cartão de Crédito', Count=1800),
        dict(Method='Pix', Count=1100),
        dict(Method='Boleto', Count=300)
    ])

def get_hourly_sales():
    """Gera mapa de calor (Dia da Semana x Hora)."""
    days = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
    hours = list(range(24))
    
    rows = []
    for day in days:
        for hour in hours:
            # Simula picos as 12h e 20h
            base = np.random.randint(10, 50)
            if 10 <= hour <= 14: base += 50
            if 18 <= hour <= 22: base += 80
            if day in ['Sábado', 'Domingo']: base *= 0.8
            
            rows.append({
                "Day": day,
                "Hour": hour,
                "Sales_Volume": base
            })
    return pd.DataFrame(rows)