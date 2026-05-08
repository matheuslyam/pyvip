import pandas as pd

def format_currency_br(value):
    """
    Formata um valor float para moeda brasileira (R$ X.XXX,XX).
    Ex: 142302.59 -> "R$ 142.302,59"
    """
    if value is None:
        return "R$ 0,00"
    
    # Formata com padrão americano primeiro: 142,302.59
    formatted = f"{value:,.2f}"
    
    # Substitui temporariamente para evitar conflito
    formatted = formatted.replace(",", "X").replace(".", ",").replace("X", ".")
    
    return f"R$ {formatted}"

def format_percent_br(value):
    """
    Formata um valor float (ex: 0.125) para porcentagem brasileira (12,50%).
    Se o valor já vier em base 100 (ex: 12.5), ajusta conforme necessário.
    Assumimos aqui que a entrada é decimal (0.12 = 12%).
    Mas o dashboard atual parece passar valores já multiplicados em alguns casos.
    Vamos padronizar: o 'value' esperado aqui é o número 'bruto' da porcentagem?
    
    No app.py atual:
    conversion = df_sales['Conversion_Rate'].mean() * 100 (resulta em 2.99)
    Display usa: f"{conversion:.2f}%" -> "2.99%"
    
    Então essa função receberá o valor JÁ EM PORCENTAGEM (ex: 2.99) ou decimal?
    Para ser seguro e flexível, vamos aceitar o número que será exibido.
    Ex: se passar 2.99, retorna "2,99%".
    """
    if value is None:
        return "0,00%"
        
    formatted = f"{value:.2f}"
    formatted = formatted.replace(".", ",")
    return f"{formatted}%"

def format_date_br(date_obj):
    """
    Formata datetime/Timestamp para dd/mm/yyyy HH:MM
    """
    if date_obj is None:
        return ""
    try:
        return date_obj.strftime("%d/%m/%Y %H:%M")
    except AttributeError:
        return str(date_obj)

def format_int_br(value):
    """
    Formata inteiro para padrão BR (milhar com ponto).
    Ex: 15000 -> "15.000"
    """
    if value is None:
        return "0"
    try:
        val = int(value)
        return f"{val:,}".replace(",", ".")
    except (ValueError, TypeError):
        return str(value)

def clean_creative_name(text):
    """
    Limpa nomes técnicos de criativos.
    Ex: "Vid_Depoimento_Cliente" -> "Depoimento Cliente"
    """
    if not isinstance(text, str):
        return str(text)
    
    cleaned = text.replace("Img_", "").replace("Vid_", "").replace("_", " ")
    return cleaned.strip().title()

def safe_div(numerator, denominator):
    """
    Realiza divisão segura, retornando 0 se o denominador for 0.
    """
    if denominator == 0 or pd.isna(denominator):
        return 0
    return numerator / denominator

