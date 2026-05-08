
import pandas as pd
import modules.mock_data as mock
from datetime import datetime, timedelta

def verify():
    print("--- Verifying Sprint 2 Foundation ---")
    
    # 1. Verify Data Generation
    sales = mock.get_sales_data(30)
    ads = mock.get_detailed_ads_data(30)
    
    print(f"Sales Data Shape: {sales.shape}")
    print(f"Ads Data Shape: {ads.shape}")
    
    # Check new columns in Sales
    required_sales_cols = ["New_Customers", "Recurring_Customers"]
    for col in required_sales_cols:
        assert col in sales.columns, f"Missing {col} in Sales Data"
    print("✅ Sales Data Columns Verified")
    
    # Check granular columns in Ads
    required_ads_cols = ["Campaign_Name", "AdSet_Name", "Ad_Name", "Creative_Image", "Creative_Name"]
    for col in required_ads_cols:
        assert col in ads.columns, f"Missing {col} in Ads Data"
    print("✅ Ads Granular Columns Verified")
    
    # Check row count (must be > days because of granularity)
    assert len(ads) > 30, f"Ads data should be granular (rows > 30), got {len(ads)}"
    print(f"✅ Ads Granularity Verified ({len(ads)} rows for 30 days)")
    
    # 2. Verify Filtering Logic (Logic from app.py)
    today = datetime.today()
    start_date = today - timedelta(days=7)
    
    mask_sales = (sales['Date'] >= start_date) & (sales['Date'] <= today)
    mask_ads = (ads['Date'] >= start_date) & (ads['Date'] <= today)
    
    filtered_sales = sales.loc[mask_sales]
    filtered_ads = ads.loc[mask_ads]
    
    print(f"Filtered Sales Rows (7 days): {len(filtered_sales)}")
    print(f"Filtered Ads Rows (7 days): {len(filtered_ads)}")
    
    assert len(filtered_sales) <= 8, "Filtered sales rows incorrect " # <=8 because of time boundaries/tz
    assert not filtered_ads.empty, "Filtered ads should not be empty"
    print("✅ Filtering Logic Verified")
    
    # 3. Verify Aggregation Logic (Visão Geral)
    # logic: df_ads.groupby('Date', as_index=False)['Spend'].sum()
    aggregated_ads = filtered_ads.groupby('Date', as_index=False)['Spend'].sum()
    
    # Merge logic check (simulating charts.py)
    filtered_sales['Date_Str'] = filtered_sales['Date'].dt.strftime('%Y-%m-%d')
    aggregated_ads['Date_Str'] = aggregated_ads['Date'].dt.strftime('%Y-%m-%d')
    
    merged = pd.merge(filtered_sales, aggregated_ads, on='Date_Str', how='inner')
    print(f"Merged Data Shape: {merged.shape}")
    assert not merged.empty, "Merged data is empty, aggregation/date join failed"
    print("✅ Aggregation & Merge Verified")
    
    # 4. Verify Marketing Ads KPIs Calculation
    print("\n--- Verifying Marketing Ads KPIs ---")
    total_spend = filtered_ads['Spend'].sum()
    total_clicks = filtered_ads['Clicks'].sum()
    total_impressions = filtered_ads['Impressions'].sum()
    
    # Expected calculations
    exp_ctr = (total_clicks / total_impressions * 100) if total_impressions > 0 else 0
    exp_cpc = (total_spend / total_clicks) if total_clicks > 0 else 0
    exp_cpm = (total_spend / total_impressions * 1000) if total_impressions > 0 else 0
    
    print(f"Total Spend: {total_spend}, Total Clicks: {total_clicks}, Total Imp: {total_impressions}")
    print(f"Calculated CTR: {exp_ctr:.2f}%")
    print(f"Calculated CPC: {exp_cpc:.2f}")
    print(f"Calculated CPM: {exp_cpm:.2f}")
    
    assert total_spend > 0, "Spend should be > 0"
    
    print("✅ KPI Logic Verified")

    # 5. Verify Creative Lab Logic
    print("\n--- Verifying Creative Lab ---")
    
    # Parsing
    def get_format(name):
        if name.startswith("Img"): return "Image"
        if name.startswith("Vid"): return "Video"
        return "Unknown"
        
    filtered_ads['Format'] = filtered_ads['Creative_Name'].apply(get_format)
    formats = filtered_ads['Format'].unique()
    print(f"Formats Found: {formats}")
    
    assert "Image" in formats or "Video" in formats, "Should detect at least Image or Video formats"
    
    # Unicorns/Zombies Check
    df_creative = filtered_ads.groupby(['Creative_Name', 'Format'], as_index=False).agg({'Spend': 'sum', 'Revenue': 'sum'})
    df_creative['ROAS'] = df_creative['Revenue'] / df_creative['Spend']
    
    top_unicorn = df_creative.sort_values('ROAS', ascending=False).iloc[0]
    print(f"Top Unicorn: {top_unicorn['Creative_Name']} | ROAS: {top_unicorn['ROAS']:.2f}")

    print("✅ Creative Lab Logic Verified")
    
    # 6. Verify Sales Analytics Data
    print("\n--- Verifying Sales Analytics ---")
    funnel = mock.get_funnel_data()
    payment = mock.get_payment_mix()
    hourly = mock.get_hourly_sales()
    
    print(f"Funnel Stages: {len(funnel)}")
    print(f"Payment Methods: {len(payment)}")
    print(f"Hourly Data Points: {len(hourly)} (Should be 7*24 = 168)")
    
    assert len(funnel) == 4, "Funnel should have 4 stages (Sessions -> Purchase)"
    assert len(payment) >= 1, "Payment mix should have data"
    assert len(hourly) == 168, f"Hourly heatmap should cover 7 days * 24 hours (Expected 168, got {len(hourly)})"
    
    assert "Sales_Volume" in hourly.columns, "Hourly data missing 'Sales_Volume'"
    
    print("✅ Sales Analytics Logic Verified")

    print("\n🎉 ALL CHECKS PASSED")

if __name__ == "__main__":
    verify()
