import pandas as pd
import sys
import os

# Setup paths
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from domain.database import SessionLocal
from domain.models import MarketingMetric

def parse_currency(val):
    if pd.isna(val): return 0.0
    s = str(val).replace('R$', '').replace(' ', '').strip()
    s = s.replace('.', '').replace(',', '.')
    try:
        return float(s)
    except:
        return 0.0

def parse_int(val):
    if pd.isna(val): return 0
    if isinstance(val, (int, float)):
        return int(val)
        
    s = str(val).replace('.', '').strip()
    try:
        return int(s)
    except:
        return 0

def verify_data(csv_path, tenant_id="demo_client"):
    print(f"🔍 Verifying Data Integrity for Tenant: {tenant_id}")
    print(f"📂 CSV Source: {csv_path}")
    
    # 1. Load CSV (Source of Truth)
    # Use dtype=str to mimic Importer
    try:
        df_csv = pd.read_csv(csv_path, dtype=str)
    except:
        df_csv = pd.read_csv(csv_path, encoding='latin1', dtype=str)
        
    # Standardize CSV
    df_csv.columns = [c.strip() for c in df_csv.columns]
    
    print(f"   📄 Raw CSV Rows: {len(df_csv)}")
    
    # Debug: Check date column unique values
    print(f"   📅 Unique Dates: {df_csv['Dia'].unique()}")
    
    # Filter valid rows (skip totals)
    df_csv = df_csv[~df_csv['Dia'].astype(str).str.lower().str.contains('total', na=False)]
    
    print(f"   📉 Filtered Rows (No Totals): {len(df_csv)}")
    
    # --- PRE-PROCESSING & AGGREGATION (Mimic Importer) ---
    df_csv['spend'] = df_csv['Valor usado (BRL)'].apply(parse_currency)
    df_csv['conversions'] = df_csv['Resultados'].apply(parse_int)
    df_csv['impressions'] = df_csv['Impressões'].apply(parse_int)
    df_csv['link_clicks'] = df_csv['Cliques no link únicos'].apply(parse_int)
    
    # Handle Total Clicks (New Column)
    if 'Cliques no link' in df_csv.columns:
        df_csv['clicks'] = df_csv['Cliques no link'].apply(parse_int)
    else:
        df_csv['clicks'] = df_csv['Cliques no link únicos'].apply(parse_int)

    # Group By to match DB Granularity
    agg_df = df_csv.groupby(['Dia', 'Nome da campanha']).sum().reset_index()
    
    # Calculate CSV Totals FROM AGGREGATED DF
    csv_spend = agg_df['spend'].sum()
    csv_clicks = agg_df['clicks'].sum() # Verify Total Clicks now
    agg_df['link_clicks'].sum()
    csv_conversions = agg_df['conversions'].sum()
    csv_impressions = agg_df['impressions'].sum()
    
    print("\n📊 CSV TOTALS (Source of Truth):")
    print(f"   💰 Spend:       R$ {csv_spend:,.2f}")
    print(f"   👁️ Impressions: {csv_impressions:,}")
    print(f"   🖱️ Clicks:      {csv_clicks:,}")
    print(f"   ✨ Conversions: {csv_conversions:,}")
    
    # 2. Load DB Data
    db = SessionLocal()
    metrics = db.query(MarketingMetric).filter(MarketingMetric.tenant_id == tenant_id).all()
    
    db_spend = sum(m.spend for m in metrics)
    db_impressions = sum(m.impressions for m in metrics)
    db_clicks = sum(m.link_clicks or 0 for m in metrics) # We map link_clicks
    db_conversions = sum(m.conversions for m in metrics)
    
    print("\n🗄️  DATABASE TOTALS:")
    print(f"   💰 Spend:       R$ {db_spend:,.2f}")
    print(f"   👁️ Impressions: {db_impressions:,}")
    print(f"   🖱️ Clicks:      {db_clicks:,}")
    print(f"   ✨ Conversions: {db_conversions:,}")
    
    # 3. Comparison
    print("\n⚖️  COMPARISON (Delta):")
    
    diff_spend = db_spend - csv_spend
    diff_conv = db_conversions - csv_conversions
    
    print(f"   Spend Diff:       {diff_spend:+.2f}")
    print(f"   Conversions Diff: {diff_conv:+}")
    
    if abs(diff_spend) < 1.0 and diff_conv == 0:
        print("\n✅ PASS: Data matches source of truth.")
    else:
        print("\n❌ FAIL: Data mismatch detected.")
        if diff_conv != 0:
            print(f"   ⚠️ Conversions Mismatch! Expected {csv_conversions}, Got {db_conversions}")
            ratio = db_conversions / csv_conversions if csv_conversions > 0 else 0
            print(f"   ⚠️ Ratio: {ratio:.2f}x")
            
    db.close()

if __name__ == "__main__":
    import sys
    csv_file = sys.argv[1] if len(sys.argv) > 1 else "data_export.csv"
    tenant_id = os.getenv("TENANT_ID", "demo_client")

    if not os.path.exists(csv_file):
        print(f"❌ File not found: {csv_file}")
        print("Usage: python verify_data_integrity.py <path_to_csv>")
        sys.exit(1)

    verify_data(csv_file, tenant_id)
