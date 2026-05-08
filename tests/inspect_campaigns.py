import sys
import os

# Go up to the root directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from domain.database import SessionLocal
from domain.models import MarketingMetric

def inspect_campaigns():
    db = SessionLocal()
    metrics = db.query(MarketingMetric).all()
    
    print(f"Total Rows: {len(metrics)}")
    print("-" * 60)
    print(f"{'Date':<12} | {'Campaign Name':<40} | {'Imp':<8} | {'Clicks':<6} | {'Conv'}")
    print("-" * 60)
    
    for m in metrics:
        print(f"{str(m.date):<12} | {m.campaign_name[:40]:<40} | {m.impressions:<8} | {m.clicks:<6} | {m.conversions}")
        
    db.close()

if __name__ == "__main__":
    inspect_campaigns()
