import os
import sys
from sqlalchemy import func

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import MarketingMetric

def verify_conversions():
    print("🕵️ Verifying Conversion Data...", flush=True)
    
    db = SessionLocal()
    try:
        # Get aggregated metrics
        metrics = db.query(
            MarketingMetric.date,
            MarketingMetric.campaign_name,
            MarketingMetric.spend,
            MarketingMetric.conversions,
            MarketingMetric.cpr,
            MarketingMetric.clicks
        ).order_by(MarketingMetric.date.desc()).limit(5).all()
        
        if not metrics:
            print("❌ No metrics found in DB.")
            return

        print("-" * 80)
        print(f"{'Date':<12} | {'Campaign':<30} | {'Spend':<10} | {'Conv.':<6} | {'CPR':<10} | {'Clicks':<6}")
        print("-" * 80)
        
        for m in metrics:
            date_str = m.date.strftime('%Y-%m-%d')
            camp_name = (m.campaign_name[:28] + '..') if len(m.campaign_name) > 28 else m.campaign_name
            spend = f"R$ {m.spend:.2f}"
            cpr = f"R$ {m.cpr:.2f}"
            print(f"{date_str:<12} | {camp_name:<30} | {spend:<10} | {m.conversions:<6} | {cpr:<10} | {m.clicks:<6}")
            
        print("-" * 80)
        
        # Check if we have ANY conversions total
        total_conv = db.query(func.sum(MarketingMetric.conversions)).scalar() or 0
        if total_conv > 0:
            print(f"✅ SUCCESS: Found {total_conv} total conversions in the database!")
        else:
            print("⚠️ WARNING: Total conversions is still 0. Check API response or date range.")

    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    verify_conversions()
